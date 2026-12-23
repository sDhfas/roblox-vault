-- ServerScriptService/Services/KaiService (ModuleScript) - 2026-12-22
-- Sukuna's cuts, SERVER AUTHORITATIVE: 1 Dismantle (the freestyle) and 2 Cleave (rush, grab, eight cuts, the toss).
-- He decides aim, hits, damage, stuns and cooldowns; the clients only draw (KaiFx remote -> StarterPlayerScripts.KaiClient -> Shared.KaiFX).
-- Numbers: Shared.KaiData. The thrown body: Shared.Ragdoll.
-- It takes these two moves over from SukunaService when it starts: SukunaService.OnCast hands them on, SukunaService.Cancel also stops
-- them. SukunaService's own code is not changed by this (Flame Arrow and World Cutting Slash stay there). Started by ServerScriptService.KaiMain.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Config = require(Shared.Config)
local EventConfig = require(Shared.EventConfig)
local Remotes = require(Shared.Remotes)
local Kai = require(Shared.KaiData)
local Clips = require(Shared.SukunaClips)
local Ragdoll = require(Shared.Ragdoll)
local StatusService = require(script.Parent:WaitForChild("StatusService"))
local DamageService = require(script.Parent:WaitForChild("DamageService"))
local Sukuna = require(script.Parent:WaitForChild("SukunaService"))

local KaiService = {}
local state = {} -- [player] = { token, phase, aim, undo }
local held = {} -- [model] = the cast that holds it
local FLAT, up = Vector3.new(1, 0, 1), Vector3.yAxis

local function now() return Workspace:GetServerTimeNow() end
local function rootOf(m) return m and m:FindFirstChild("HumanoidRootPart") end
local function fire(kind, c, d) Remotes.Get("KaiFx"):FireAllClients(kind, c, d or {}) end
local function flat(v, other)
	local f = v * FLAT
	return f.Magnitude > 0.05 and f.Unit or other
end
local function grace(c, seconds) -- AntiCheatService: what follows is ours
	c:SetAttribute("ACGraceUntil", math.max(c:GetAttribute("ACGraceUntil") or 0, now() + seconds))
end

local function liveNow(player)
	local c = player.Character
	local h, r = c and c:FindFirstChildOfClass("Humanoid"), rootOf(c)
	if h and h.Health > 0 and r and c.Parent then return c, r, h end
	return nil
end
local function live(player, st, my)
	if st.token ~= my or player.Parent ~= Players then return nil end
	return liveNow(player)
end

-- NPCs / dummy always; players only in a match, boss vs sorcerers
local function canHit(attacker, model)
	local victim = Players:GetPlayerFromCharacter(model)
	if not victim then return true end
	if ReplicatedStorage:GetAttribute("MatchState") ~= Config.States.InMatch then return false end
	return attacker:GetAttribute("Role") ~= nil and attacker:GetAttribute("Role") ~= victim:GetAttribute("Role")
end

local function multiplier(player)
	local n = 0
	if player:GetAttribute("Role") == "Boss" then
		for _, p in Players:GetPlayers() do if p:GetAttribute("Role") == "Sorcerer" then n += 1 end end
		return EventConfig.BossDamageMultiplier(n) * (player:GetAttribute("BossDmgMult") or 1)
	end
	return player:GetAttribute("BossDmgMult") or 1
end

-- a stun without dizzy stars and without the stunned pose (what the cut or the fist does to them is the animation)
local function quiet(model, h, name, seconds)
	local ends = now() + seconds
	if (model:GetAttribute("StunnedUntil") or 0) < ends then model:SetAttribute("QuietStunUntil", ends + 0.1) end
	StatusService.Apply(h, { name = name, speed = 0, jump = 0, time = seconds, attribute = "StunnedUntil" })
end
local function wake(model, h, name)
	if h.Parent then StatusService.Clear(h, name) end
	if (model:GetAttribute("QuietStunUntil") or 0) > now() then
		model:SetAttribute("StunnedUntil", nil)
		model:SetAttribute("QuietStunUntil", nil)
	end
end

local function knock(model, velocity, time)
	local r = rootOf(model)
	if not r then return end
	grace(model, time + 2)
	local a = Instance.new("Attachment")
	a.Name = "KaiKnock"
	a.Parent = r
	local lv = Instance.new("LinearVelocity")
	lv.Name = "KaiKnock"
	lv.Attachment0 = a
	lv.MaxForce = math.huge
	lv.VectorVelocity = velocity
	lv.Parent = r
	task.delay(time, function()
		lv:Destroy()
		a:Destroy()
	end)
end

-- ------------------------------------------------------------ cancel / launch
function KaiService.Cancel(player, _silent)
	local st = state[player]
	if not st then return end
	st.token += 1
	if st.phase == "Idle" then return end
	st.phase = "Idle"
	local undo = st.undo
	st.undo = nil
	if undo then pcall(undo) end
	local c = player.Character
	if c and c.Parent then fire("Cancel", c) end
end
function KaiService.Busy(player) return state[player] ~= nil and state[player].phase ~= "Idle" end

local function launch(player, st, fn, ...)
	st.token += 1
	st.phase = "Busy"
	local my, args = st.token, table.pack(...)
	task.spawn(function()
		local ok, err = pcall(fn, player, st, my, table.unpack(args, 1, args.n))
		if not ok then warn("[KaiService] " .. tostring(err)) end
		if st.token ~= my then return end
		if not ok then
			KaiService.Cancel(player)
			return
		end
		local undo = st.undo
		st.undo, st.phase = nil, "Idle"
		if undo then pcall(undo) end
	end)
end

-- rooted, no M1s, turns only where the cast turns him. Returns what puts it back
local function commit(c, h, seconds)
	local rotate, busy = h.AutoRotate, now() + seconds
	h.AutoRotate = false
	StatusService.Apply(h, { name = "KaiCast", speed = 0, jump = 0, time = seconds })
	c:SetAttribute("BusyUntil", busy)
	return function()
		if h.Parent then
			h.AutoRotate = rotate
			StatusService.Clear(h, "KaiCast")
		end
		if c:GetAttribute("BusyUntil") == busy then c:SetAttribute("BusyUntil", nil) end
	end
end

-- ------------------------------------------------------------ 1: Dismantle
local D = Kai.Dismantle
local function turned(dir, degrees)
	return degrees == 0 and dir or (CFrame.Angles(0, math.rad(degrees), 0) * dir).Unit
end

-- one cut: it is on its own once it has left his hand, and it hits when it really gets there. Every enemy in the line once, walls stop it.
local function slash(player, c, origin, dir, s, cut, side) -- (side = one of the extra ones of phase 2)
	local great = cut.great
	local M = great and D.Great or D
	local skip = Kai.Skip(c)
	local range = Kai.Reach(c, origin, dir, M.Range, skip)
	if range < 0.05 then return end -- he stands right against a wall
	local t0 = now()
	fire("Cut", c, { origin = origin, dir = dir, range = range, full = M.Range, speed = M.Speed, t0 = t0, scale = s, roll = cut.roll, great = great, side = side })
	task.spawn(function()
		local function may(model) return canHit(player, model) end
		local seen, prev = {}, 0
		while prev < range do
			RunService.Heartbeat:Wait()
			if player.Character ~= c or not c.Parent or not Sukuna.CanUse(player) then return end
			local tip = math.min(range, (now() - t0) * M.Speed)
			if tip <= prev then continue end
			for _, hit in Kai.Line(c, origin, dir, prev, tip, M.HalfWidth * s, M.Height * s, may, skip) do
				local model = hit.model
				if seen[model] or held[model] then continue end
				seen[model] = true
				local h, r = model:FindFirstChildOfClass("Humanoid"), rootOf(model)
				if DamageService.Deal(player, h, M.Damage * multiplier(player), "Sukuna") <= 0 then continue end
				if not Ragdoll.Is(model) then
					if great then
						quiet(model, h, "KaiHit", M.Stun)
						if not r.Anchored then knock(model, dir * M.Knockback + up * M.KnockUp, 0.2) end
					else
						quiet(model, h, "KaiHit", M.Stun)
					end
				end
				fire("Hit", c, { pos = r.Position, victim = model, dir = dir, roll = cut.roll, great = great, scale = s })
			end
			prev = tip
		end
	end)
end

local function runDismantle(player, st, my, dir)
	local c, root, h = live(player, st, my)
	if not c then return end
	local s, t0 = c:GetScale(), now()
	local fan = player:GetAttribute("BossPhase") == 2 and D.Fan or nil
	st.aim = dir
	grace(c, D.Free + 1)
	local free = commit(c, h, D.Free)
	st.undo = function()
		st.aim = nil
		free()
	end
	fire("Cast", c, { dir = dir, t0 = t0, scale = s, fan = fan })
	local function reach(t)
		repeat
			RunService.Heartbeat:Wait()
			if live(player, st, my) ~= c then return false end
			if (c:GetAttribute("StunnedUntil") or 0) > now() then
				KaiService.Cancel(player)
				return false
			end
		until now() - t0 >= t
		return true
	end
	for i, cut in D.Cuts do
		if not reach(cut.t) then return end
		local aim, origin = turned(st.aim, cut.turn), root.Position
		slash(player, c, origin, aim, s, cut)
		if fan and cut.great then
			slash(player, c, origin, turned(aim, fan), s, cut, true)
			slash(player, c, origin, turned(aim, -fan), s, cut, true)
		elseif fan then
			slash(player, c, origin, turned(aim, i % 2 == 0 and fan or -fan), s, cut, true)
		end
	end
	reach(D.Free)
end

-- ------------------------------------------------------------ 2: Cleave
-- A cast commits to exactly the character he pointed at. Never a bystander.
local C = Kai.Cleave
local function reachable(player, c, target)
	if typeof(target) ~= "Instance" or not target:IsA("Model") or target == c or not target:IsDescendantOf(Workspace) then return nil end
	local victim = Players:GetPlayerFromCharacter(target)
	if victim and (victim:GetAttribute("Role") ~= "Sorcerer" or player:GetAttribute("Role") ~= "Boss") then return nil end
	if not canHit(player, target) or held[target] or Ragdoll.Is(target) then return nil end
	local h, r, root = target:FindFirstChildOfClass("Humanoid"), rootOf(target), rootOf(c)
	if not h or h.Health <= 0 or not r or not r:IsA("BasePart") or not root or victim and r.Anchored then return nil end
	local d = r.Position - root.Position
	if d.Magnitude > C.Range or math.abs(d.Y) > C.MaxHeight then return nil end
	if d.Magnitude > 0.01 and Kai.Reach(c, root.Position, d.Unit, d.Magnitude) < d.Magnitude then return nil end
	return r, h
end

local function runCleave(player, st, my, _, target)
	local c, root, h = live(player, st, my)
	local body, theirs = reachable(player, c, target)
	if not c or not body then return end
	local owner = Players:GetPlayerFromCharacter(target)
	local s, k = c:GetScale(), target:GetScale()
	local start = root.Position
	local dir = flat(body.Position - start, flat(root.CFrame.LookVector, -Vector3.zAxis))
	local gap = C.Gap * s
	local time = math.clamp(((body.Position - start).Magnitude - gap) / C.Speed, 0.15, 0.36)
	grace(c, time + C.Free + 2)
	local free = commit(c, h, time + C.Free)
	local pins, was = {}, nil -- [part] = was it anchored before
	local function pin(r)
		if pins[r] == nil then pins[r] = r.Anchored end
		r.AssemblyLinearVelocity, r.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
		r.Anchored = true
	end
	st.undo = function()
		if held[target] == st then
			held[target] = nil
			theirs.BreakJointsOnDeath = was
			wake(target, theirs, "KaiHeld")
		end
		for r, a in pins do if r.Parent then r.Anchored = a end end
		free()
	end
	local function ok(alive)
		return live(player, st, my) == c and rootOf(target) == body and target:IsDescendantOf(Workspace) and (not owner or owner.Parent == Players)
			and (not alive or theirs.Health > 0 and canHit(player, target)) and (c:GetAttribute("StunnedUntil") or 0) <= now() and Sukuna.CanUse(player)
	end
	local function abort() if st.token == my then KaiService.Cancel(player) end end

	-- the rush
	pin(root)
	local t0, budget, p, skip = now(), C.Range, start, Kai.Skip(c)
	fire("Dash", c, { from = start, dir = dir, t0 = t0, time = time, victim = target, gap = gap })
	repeat
		local dt = RunService.Heartbeat:Wait()
		if not ok(true) or not reachable(player, c, target) then return abort() end
		local d = (body.Position - p) * FLAT
		if d.Magnitude > 0.1 then dir = d.Unit end
		local step = math.min(math.max(0, d.Magnitude - gap), budget, C.Speed * 1.23 * dt)
		local side = dir:Cross(up)
		for i = -1, 1 do
			if Kai.Reach(c, p + side * i * s, dir, step + s, skip) < step + s then return abort() end
		end
		p += dir * step
		budget -= step
		p = Kai.Stand(p, s, skip) or p -- (steps and kerbs: his feet stay on the ground)
		root.CFrame = CFrame.lookAt(p, p + dir)
	until now() - t0 >= time
	if ((body.Position - p) * FLAT).Magnitude > gap + 2.8 or held[target] or DamageService.IsInvulnerable(theirs) then return abort() end

	-- the hand closes. On the server the body stays where it stood; every screen hangs it from his real fist (Shared.KaiFX)
	held[target] = st
	was, theirs.BreakJointsOnDeath = theirs.BreakJointsOnDeath, false -- (killed in his hand: he still throws the body)
	pin(body)
	grace(target, C.Toss + C.Down + 3)
	local stay = body.CFrame
	t0 = now()
	quiet(target, theirs, "KaiHeld", C.Toss + C.Down + Ragdoll.Rise) -- he can do nothing until he is back on his feet
	fire("Grab", c, { victim = target, dir = dir, t0 = t0 })
	local lead = C.Lead + math.clamp(player:GetNetworkPing(), 0, 0.1) -- (so that it flies on the screens exactly when his hand opens)
	local cuts = 0
	repeat
		RunService.Heartbeat:Wait()
		if not ok(false) then return abort() end
		local t = now() - t0
		body.CFrame = stay
		while cuts < C.Cuts and t >= C.Grip + cuts * C.CutGap do
			cuts += 1
			if theirs.Health > 0 then DamageService.Deal(player, theirs, C.CutDamage * multiplier(player), "Sukuna") end
			fire("Slice", c, { i = cuts, victim = target, pos = body.Position, dir = dir })
		end
	until t >= C.Toss - lead

	-- away with it
	local at = Kai.HeldAt(C.Toss, root.CFrame, s, k)
	local keys = Clips.CleaveHeld.keys
	local pose = keys[#keys].pose
	local r = pose.root
	at *= CFrame.new(r.p * k) * CFrame.Angles(math.rad(r[1]), math.rad(r[2]), math.rad(r[3]))
	local F, W, face = C.Fling, C.Spin, root.CFrame
	local fling = face:VectorToWorldSpace(Vector3.new(F.Right, F.Up, -F.Forward)) * math.sqrt(s)
	local spin = face:VectorToWorldSpace(Vector3.new(W.Right, W.Up, -W.Forward))
	held[target] = nil
	theirs.BreakJointsOnDeath = was -- (Ragdoll keeps him in one piece from here on and puts this back)
	Ragdoll.Start(target, { time = lead + C.Down, lead = lead, cf = at, pose = pose, velocity = fling, spin = spin, ignore = c, anchored = pins[body] })
	pins[body] = nil
	local own = owner and owner.Parent == Players
	if own then grace(target, C.Down + 2) end
	fire("Toss", c, { victim = target, dir = dir, velocity = fling, t0 = t0 })
	local function rest(t)
		while now() - t0 < t do
			RunService.Heartbeat:Wait()
			if live(player, st, my) ~= c then return false end
		end
		return true
	end
	if not rest(C.Toss) then return end
	if theirs.Health > 0 then DamageService.Deal(player, theirs, C.ThrowDamage * multiplier(player), "Sukuna") end
	root.Anchored = pins[root]
	pins[root] = nil
	rest(C.Free)
end

-- ------------------------------------------------------------ cast entry (SukunaService.OnCast hands it on)
local RUN = { [D.Id] = { D, runDismantle }, [C.Id] = { C, runCleave } }
function KaiService.OnCast(player, moveId, aim, target)
	if typeof(aim) ~= "Vector3" or not (aim.Magnitude < 1e7) or not Sukuna.CanUse(player) or player:GetAttribute("Rolling") then return end
	local c, root, h = liveNow(player)
	if not c then return end
	local M, t = RUN[moveId][1], now()
	if (c:GetAttribute("StunnedUntil") or 0) > t or (c:GetAttribute("MissLockUntil") or 0) > t or (c:GetAttribute("ConstrictedUntil") or 0) > t then return end
	local st = state[player]
	if not st then
		st = { token = 0, phase = "Idle" }
		state[player] = st
	end
	if st.phase ~= "Idle" or t < (player:GetAttribute("CdEnd_" .. moveId) or 0) - 0.15 then return end
	if StatusService.Has(h, "EmberDraw") or StatusService.Has(h, "SukunaWorld") then return end -- he is drawing the arrow / chanting
	if held[c] or root.Anchored or Ragdoll.Is(c) then return end
	if M == C then
		local body = reachable(player, c, target)
		if not body then return end
		aim = body.Position
	end
	if not player:GetAttribute("DevNoCooldowns") then
		player:SetAttribute("CdEnd_" .. moveId, t + M.Cooldown * (player:GetAttribute("BossCdMult") or 1)) -- (phase 2 shortens every cooldown)
	end
	launch(player, st, RUN[moveId][2], flat(aim - root.Position, flat(root.CFrame.LookVector, -Vector3.zAxis)), target)
end

function KaiService.Start()
	Remotes.Get("KaiFx")
	-- where he points while he throws: only taken during Dismantle, only the flat direction is kept
	Remotes.Get("KaiAim").OnServerEvent:Connect(function(player, d)
		local st = state[player]
		if not st or not st.aim or typeof(d) ~= "Vector3" then return end
		local f = d * FLAT
		if f.Magnitude == f.Magnitude and f.Magnitude > 1e-3 and f.Magnitude < 1e6 then st.aim = f.Unit end
	end)
	local cast, cancel = Sukuna.OnCast, Sukuna.Cancel
	function Sukuna.OnCast(player, moveId, aim, target)
		if RUN[moveId] then return KaiService.OnCast(player, moveId, aim, target) end
		if KaiService.Busy(player) then return end -- one technique at a time
		return cast(player, moveId, aim, target)
	end
	function Sukuna.Cancel(player, silent)
		KaiService.Cancel(player, silent)
		return cancel(player, silent)
	end
	Players.PlayerRemoving:Connect(function(p)
		KaiService.Cancel(p)
		state[p] = nil
	end)
end

return KaiService
