-- ServerScriptService/NightTest (Script) - TEST ONLY, not part of the game. Does nothing unless Studio starts it as a multiplayer test:
--   game:GetService("StudioTestService"):ExecuteMultiplayerTestAsync(4, { Suite = "night", Players = 4 })      (plugin / command bar; returns the report)
-- Plays real rounds with simulated players and checks what must always be true. Partner: StarterPlayerScripts/NightTestClient.
local STS = game:GetService("StudioTestService")
local okArgs, args = pcall(function() return STS:GetTestArgs() end)
if not okArgs or type(args) ~= "table" or args.Suite ~= "night" then return end

local Players, RS, SS, WS = game:GetService("Players"), game:GetService("ReplicatedStorage"), game:GetService("ServerStorage"), game:GetService("Workspace")
local Stats, Run = game:GetService("Stats"), game:GetService("RunService")
local rep, t0, pass, fail = {}, os.clock(), 0, 0
local function say(s) table.insert(rep, string.format("%5.1f  %s", os.clock() - t0, s)) end
local function check(name, ok, detail)
	if ok then pass += 1 else fail += 1 end
	say((ok and "PASS  " or "FAIL  ") .. name .. (detail ~= nil and "   [" .. tostring(detail) .. "]" or ""))
end
local serverErrors = {}
game:GetService("LogService").MessageOut:Connect(function(m, kind)
	if (kind == Enum.MessageType.MessageError or kind == Enum.MessageType.MessageWarning) and #serverErrors < 25 and not m:find("DataStore") and not m:find("StudioAccessToApis") then table.insert(serverErrors, m:sub(1, 260)) end
end)
-- slow frames on the server, by what was going on
local hb = { n = 0, worst = 0, slow = {} }
Run.Heartbeat:Connect(function(dt)
	hb.n += 1
	if dt > hb.worst then hb.worst = dt end
	if dt > 0.05 then table.insert(hb.slow, string.format("%s %.0f ms", tostring(RS:GetAttribute("MatchState")), dt * 1000)) end
end)
local function frames(label)
	say(string.format("      server %s: worst frame %.0f ms, over 50 ms: %d %s | sends %.0f kB/s + physics %.0f kB/s", label, hb.worst * 1000, #hb.slow, table.concat(hb.slow, ", ", 1, math.min(5, #hb.slow)), Stats.DataSendKbps, Stats.PhysicsSendKbps))
	hb.n, hb.worst, hb.slow = 0, 0, {}
end

-- ------------------------------------------------------------ talking to the clients
local ev = Instance.new("RemoteEvent")
ev.Name = "NightTest"
ev.Parent = RS
local answers, counter = {}, 0
ev.OnServerEvent:Connect(function(p, id, data) answers[id] = data end)
local function ask(p, what, ...)
	counter += 1
	local id = counter
	ev:FireClient(p, id, what, ...)
	local w = os.clock()
	while answers[id] == nil and os.clock() - w < 10 and p.Parent do task.wait() end
	return answers[id]
end
local function tell(p, what, ...) ev:FireClient(p, 0, what, ...) end

local function hum(p) local c = p.Character return c and c:FindFirstChildOfClass("Humanoid") end
local function root(p) local c = p.Character return c and c:FindFirstChild("HumanoidRootPart") end
local function hp(p) local h = hum(p) return h and h.Health or -1 end
local Damage = require(game.ServerScriptService.Services.DamageService)
local Config = require(RS.Shared.EventConfig)
-- every loss of health, with what the damage service knows about it
local lastHit = {}
Damage.OnDamage(function(attacker, h, dealt, source) lastHit[h] = string.format("%s %s %.1f", attacker and attacker.Name or "-", tostring(source), dealt) end)
local function watch(p)
	local function on(c)
		local h = c:WaitForChild("Humanoid", 10)
		local old = h.Health
		h.HealthChanged:Connect(function(new)
			local lost = old - new
			old = new
			if lost > 2 then
				local at = c:FindFirstChild("HumanoidRootPart") and c.HumanoidRootPart.Position or Vector3.zero
				task.defer(function() say(string.format("      %s: -%.1f (%.1f left) at %.0f %.1f %.0f, %s, last hit: %s", p.Name, lost, new, at.X, at.Y, at.Z, h:GetState().Name, tostring(lastHit[h]))) lastHit[h] = nil end)
			end
		end)
	end
	if p.Character then task.spawn(on, p.Character) end
	p.CharacterAdded:Connect(on)
end
Players.PlayerAdded:Connect(watch)
for _, p in Players:GetPlayers() do watch(p) end
-- a standing place at x, z (raycast to the real ground, characters ignored)
local function ground(x, z, y0)
	local rp = RaycastParams.new()
	local skip = {}
	for _, p in Players:GetPlayers() do table.insert(skip, p.Character) end
	rp.FilterType, rp.FilterDescendantsInstances, rp.RespectCanCollide = Enum.RaycastFilterType.Exclude, skip, true
	local h = WS:Raycast(Vector3.new(x, y0 + 8, z), Vector3.new(0, -80, 0), rp)
	return Vector3.new(x, (h and h.Position.Y or y0 - 3) + 3.05, z)
end
local function put(p, pos, look)
	local c = p.Character
	pos = ground(pos.X, pos.Z, pos.Y) + Vector3.new(0, 3 * (c:GetScale() - 1), 0)
	c:SetAttribute("ACGraceUntil", WS:GetServerTimeNow() + 4)
	c:PivotTo(CFrame.lookAt(pos, Vector3.new(look.X, pos.Y, look.Z)))
end
local function untilTrue(seconds, fn) local w = os.clock() while os.clock() - w < seconds do if fn() then return true, os.clock() - w end task.wait(0.05) end return false, seconds end
local function state() return RS:GetAttribute("MatchState") end
local function lobby() local s = state() return s == "Lobby" or s == "Intermission" end
local function names(l) local n = {} for _, p in l do table.insert(n, p.Name) end return table.concat(n, ",") end
local function bosses() local l = {} for _, p in Players:GetPlayers() do if p:GetAttribute("Role") == "Boss" then table.insert(l, p) end end return l end
local function sorcerers() local l = {} for _, p in Players:GetPlayers() do if p:GetAttribute("Role") == "Sorcerer" then table.insert(l, p) end end return l end

local function finish()
	local errs = {}
	for _, p in Players:GetPlayers() do
		local s = ask(p, "errors")
		if type(s) == "table" then for _, e in s do errs[e] = (errs[e] or 0) + 1 end end
	end
	local n = 0
	for e, k in errs do n += 1 say("      client message x" .. k .. ": " .. e) end
	check("no errors or warnings on any client", n == 0, n)
	for _, e in serverErrors do say("      server message: " .. e) end
	check("no errors or warnings on the server", #serverErrors == 0, #serverErrors)
	local strikes = {}
	for _, p in Players:GetPlayers() do if p:GetAttribute("ACStrikes") then table.insert(strikes, p.Name .. " " .. p:GetAttribute("ACStrikes")) end end
	check("anti-cheat never struck an honest player", #strikes == 0, table.concat(strikes, ", "))
	STS:EndTest(string.format("%d passed, %d failed, %.0f s, %d players, lag %s\n", pass, fail, os.clock() - t0, args.Players or 0, tostring(args.Lag)) .. table.concat(rep, "\n"))
end

-- the four classes of 2026-12-23 against a real Sukuna, seen by everybody ({ Kit = "new", Players = 5 })
local NEW = {
	RyuIshigori = { m1 = 32, { "GraniteBlast", 20, 1.6 }, { "ChargedBeam", 34, 3.4 }, { "EnergyBarrage", 25, 2.2 }, { "MaximumGraniteBlast", 40, 3.2 } },
	HajimeKashimo = { m1 = 36, { "LightningBolt", 18, 1.4 }, { "ElectricShockwave", 20, 1.7 }, { "ChargedStaffThrow", 24, 2.2 }, { "LightningBurst", 44, 2.8 } },
	Choso = { m1 = 32, { "ChosoPiercing", 22, 1.6 }, { "Supernova", 27, 2.2 }, { "BloodMeteorite", 26, 1.7 }, { "BloodWave", 28, 2.2 } },
	Mechamaru = { m1 = 36, { "UltraCannon", 20, 1.7 }, { "MissileBarrage", 28, 2.4 }, { "RepulsionBlast", 14, 1.6 }, { "MaximumCannon", 44, 3.6 } },
}
local function newKits(list, boss)
	put(boss, Vector3.new(0, 4.2, 1500), Vector3.new(0, 4.2, 1480))
	task.wait(0.8)
	local center = root(boss).Position
	local s = sorcerers()
	local function home(p, back)
		put(boss, center, center + Vector3.new(0, 0, -20))
		for i, q in s do if q ~= p then put(q, center + Vector3.new(i % 2 == 0 and 30 or -30, -1, 24 + i * 4), center) end end
		put(p, center + Vector3.new(0, -1, -back), center)
		task.wait(0.7)
	end
	for _, p in s do
		local id = p:GetAttribute("Class")
		local kit = NEW[id]
		if not kit then continue end
		local friend, other = s[1] == p and s[2] or s[1], s[#s] == p and s[#s - 1] or s[#s]
		for _, m in kit do
			if type(m) ~= "table" then continue end
			home(p, 13)
			put(friend, center + Vector3.new(4, -1, 0), center) -- somebody of his own side stands right next to Sukuna
			task.wait(0.5)
			local h0, f0, speed0, seen, slowest = hp(boss), hp(friend), hum(boss).WalkSpeed, 0, 99
			tell(p, "cast", m[1], center)
			local w = os.clock()
			while os.clock() - w < m[3] do
				task.wait(0.2)
				local st = ask(other, "state")
				if type(st) == "table" then seen = math.max(seen, st.fx) end
				slowest = math.min(slowest, hum(boss).WalkSpeed)
			end
			local lost = h0 - hp(boss)
			check(string.format("%s: %s", id, m[1]), math.abs(lost - m[2]) < 0.6 and hp(friend) == f0 and seen > 0, string.format("%.1f of %d, friend -%.1f, %d parts seen by %s, Sukuna's speed %s, slowest %s", lost, m[2], f0 - hp(friend), seen, other.Name, tostring(speed0), tostring(slowest)))
			task.wait(0.6)
			local up = hum(p)
			if up.WalkSpeed ~= 16 and hp(p) == 100 then task.wait(1.4) check(id .. " walks normally again", up.WalkSpeed == 16, up.WalkSpeed) end
		end
		home(p, 4.6)
		local h0 = hp(boss)
		ask(p, "m1", 4, 0.62, Vector3.new(0, 0, 1))
		task.wait(0.6)
		check(id .. ": the four punches", math.abs(h0 - hp(boss) - kit.m1) < 0.6, string.format("%.1f of %d", h0 - hp(boss), kit.m1))
	end
	frames("one after the other")
	-- the big ones at once
	task.wait(8)
	put(boss, center, center + Vector3.new(0, 0, -20))
	for i, p in s do local a = i / #s * 6.283 put(p, center + Vector3.new(math.cos(a) * 14, -1, math.sin(a) * 14), center) end
	task.wait(0.8)
	local h0 = hp(boss)
	for _, p in s do for k = 1, 3 do local m = NEW[p:GetAttribute("Class")] if m then tell(p, "cast", m[k][1], center) end end end
	task.wait(5)
	check("all four at once", h0 - hp(boss) > 50, string.format("%.1f damage", h0 - hp(boss)))
	frames("all four at once")
	-- Sukuna falls while they are still casting
	for _, p in s do local m = NEW[p:GetAttribute("Class")] if m then tell(p, "cast", m[2][1], center) end end
	task.wait(0.35)
	Damage.Deal(s[1], hum(boss), 1e6, "test")
	check("Sukuna falls, the round ends", untilTrue(4, function() return state() == "Ending" end))
	check("back to the lobby", untilTrue(18, lobby))
	task.wait(4)
	local left = {}
	for _, p in Players:GetPlayers() do local st = ask(p, "state") if type(st) ~= "table" or st.wheels ~= 0 or st.fx > 0 then table.insert(left, p.Name .. " fx " .. (type(st) == "table" and st.fx or "?")) end end
	check("nothing is left over on the clients", #left == 0, table.concat(left, "; "))
	local bad = {}
	for _, p in Players:GetPlayers() do local h, r = hum(p), root(p) if not h or h.WalkSpeed ~= 16 or not r or r.Anchored or h.Health ~= h.MaxHealth then table.insert(bad, p.Name) end end
	check("everybody walks, nobody is anchored", #bad == 0, table.concat(bad, ","))
	-- the roll: rarities keep their odds, every new class can come out
	local Data = require(RS.Shared.ClassData)
	local CS = require(game.ServerScriptService.Services.ClassService)
	local count, rare, n, who = {}, {}, 0, Players:GetPlayers()[1]
	CS.AddCurrency(who, 0, 4000)
	for i = 1, 4000 do
		local ok, id = CS.Spin(who, false)
		if not ok then break end
		n += 1
		count[id] = (count[id] or 0) + 1
		local r = Data.Classes[id].Rarity
		rare[r] = (rare[r] or 0) + 1
		if i % 200 == 0 then task.wait() end
	end
	local t, off = {}, false
	for r, k in rare do table.insert(t, string.format("%s %.1f%%", r, k / n * 100)) end
	for id, k in count do table.insert(t, string.format("%s %.1f%%", id, k / n * 100)) end
	for id in NEW do if not count[id] then off = true end end
	check("class roll: all four can come out", not off and n >= 4000, n .. " rolls: " .. table.concat(t, ", "))
end

local function suite()
	local want = args.Players or 4
	local all = untilTrue(60, function() return #Players:GetPlayers() >= want end)
	local list = Players:GetPlayers()
	table.sort(list, function(a, b) return a.UserId > b.UserId end)
	check("everybody joined", all, #list)
	check("everybody's save loaded", untilTrue(30, function() for _, p in list do if not p:GetAttribute("DataLoaded") then return false end end return true end))
	check("everybody has a body in the lobby", untilTrue(20, function() for _, p in list do if not root(p) or hp(p) <= 0 then return false end end return true end))
	check("every client answers", (function() for _, p in list do if ask(p, "ready") ~= true then return false end end return true end)())
	do
		local w = os.clock()
		for _ = 1, 5 do ask(list[1], "ready") end
		say(string.format("      there and back again: %.0f ms", (os.clock() - w) / 5 * 1000))
	end
	local dev = SS:WaitForChild("DevTools")
	local match, event = dev:WaitForChild("MatchDebug"), dev:WaitForChild("EventDebug")
	local kits = { "YukiTsukumo", "NoritoshiKamo", "MaiZenin", "ReggieStar", "YukiTsukumo", "NoritoshiKamo", "ReggieStar", "MaiZenin" }
	if args.Kit == "new" then kits = { "RyuIshigori", "HajimeKashimo", "Choso", "Mechamaru", "YukiTsukumo" } end
	for i, p in list do tell(p, "class", kits[i]) end
	check("class change arrives", untilTrue(6, function() for i, p in list do if p:GetAttribute("Class") ~= kits[i] then return false end end return true end))
	local base = #WS:GetDescendants()

	-- ---- lobby: nobody can hurt anybody
	local a, b = list[1], list[2]
	local spot = root(a).Position
	put(b, spot + Vector3.new(0, 0.5, -4), spot) put(a, spot + Vector3.new(0, 0.5, 0), spot + Vector3.new(0, 0, -4)) task.wait(0.6)
	ask(a, "m1", 4, 0.5)
	task.wait(0.5)
	check("no damage between players in the lobby", hp(b) == 100, hp(b))
	frames("lobby")

	-- ---- round 1
	local boss = list[#list]
	event:Invoke("forceBoss", boss.UserId)
	match:Invoke("force", args.Kit == "new" and 260 or 95, 2)
	check("the round starts", untilTrue(50, function() return state() == "InMatch" end))
	check("everybody gets a role", untilTrue(25, function() return #bosses() + #sorcerers() == #list end), #bosses() .. " + " .. #sorcerers())
	check("exactly one Sukuna, the one who was drawn", #bosses() == 1 and bosses()[1] == boss, names(bosses()))
	check("everybody stands in the arena", untilTrue(25, function() for _, p in list do local r = root(p) if not r or r.Position.Z < 900 then return false end end return true end))
	task.wait(Config.Roles.Arrival.Length - 1)
	local ok, took = untilTrue(25, function() return root(boss) and not root(boss).Anchored and math.abs(boss.Character:GetScale() - 1.4) < 0.01 end)
	check("Sukuna has walked in, 1.4x, free to move", ok, string.format("%.1f s", took))
	check("Sukuna's health fits the number of sorcerers", hum(boss) and hum(boss).MaxHealth > 2000 and hp(boss) == hum(boss).MaxHealth, hp(boss))
	task.wait(1.5)
	local wheels = {}
	for _, p in list do local s = ask(p, "state") table.insert(wheels, type(s) == "table" and s.wheels or -1) end
	check("every client sees one wheel above him", (function() for _, n in wheels do if n ~= 1 then return false end end return true end)(), table.concat(wheels, " "))
	check("nobody is stuck behind the black screen", (function() for _, p in list do local s = ask(p, "state") if type(s) ~= "table" or s.black < 0.95 then return false end end return true end)())
	frames("round start")
	if args.Kit == "new" then return newKits(list, boss) end

	-- friends
	local s = sorcerers()
	table.sort(s, function(x, y) return x.UserId > y.UserId end)
	put(boss, Vector3.new(0, 4.2, 1640), Vector3.new(0, 4.2, 1600)) -- (he arrives at the edge of the arena: outside it there is no ground)
	task.wait(0.8)
	local center = root(boss).Position
	local yuki, kamo, mai = s[1], s[2], s[3]
	say(string.format("      Sukuna at %.0f %.1f %.0f", center.X, center.Y, center.Z))
	put(kamo, Vector3.new(center.X + 24, center.Y, center.Z + 26), Vector3.new(center.X + 24, center.Y, center.Z + 40))
	put(yuki, Vector3.new(center.X + 24, center.Y, center.Z + 30), Vector3.new(center.X + 24, center.Y, center.Z + 26)) task.wait(0.9)
	local before = hp(kamo)
	ask(yuki, "m1", 4, 0.5) task.wait(0.4)
	check("sorcerers cannot hurt each other", hp(kamo) == before, hp(kamo) .. " of " .. before)

	-- everybody on Sukuna at once: every hit counts once
	local full = hp(boss)
	local ring = {}
	for i, p in s do
		local w = (i - 1) / #s * math.pi * 2
		local at = center + Vector3.new(math.cos(w) * 4.6, -1, math.sin(w) * 4.6)
		put(p, at, center)
		ring[i] = at
	end
	task.wait(0.8)
	local expected = 0
	for i, p in s do
		local c = p:GetAttribute("Class")
		if c == "YukiTsukumo" then tell(p, "m1", 3, 0.55) expected += 15
		elseif c == "NoritoshiKamo" then tell(p, "m1", 3, 0.55, (center - ring[i]).Unit) expected += 19
		elseif c == "ReggieStar" then tell(p, "m1", 3, 0.55, (center - ring[i]).Unit) expected += 16
		elseif c == "MaiZenin" then tell(p, "gun", 3, 0.4, (center - ring[i]).Unit) expected += 18 end
	end
	task.wait(3)
	local lost = full - hp(boss)
	check("several attackers at once: the damage adds up", math.abs(lost - expected) < 0.6 or (lost > expected and (lost - expected) % 6 < 0.6), string.format("%.1f, expected %.1f (golden rounds +6)", lost, expected))
	check("the server's tally matches", (function() local n = 0 for _, p in s do n += p:GetAttribute("EncounterDamage") or 0 end return math.abs(n - lost) <= #s end)())
	frames("fight")
	if args.Until == "fight" then return end

	-- a cooldown is a cooldown
	put(yuki, Vector3.new(center.X, center.Y - 1, center.Z + 9), center) task.wait(0.6)
	do
		local h0 = hp(boss)
		for _, w in { 0.35, 2.4, 2 } do tell(yuki, "cast", "GarudaWhip", root(boss).Position) task.wait(w) end
		check("a move on cooldown does nothing", math.abs(h0 - hp(boss) - 22) < 0.6, string.format("%.1f damage, one lash is 22", h0 - hp(boss)))
	end
	-- stunned in the middle of a wind-up
	if kamo then
		put(kamo, Vector3.new(center.X, center.Y - 1, center.Z - 18), center) task.wait(0.6)
		local h0 = hp(boss)
		tell(kamo, "cast", "PiercingBlood", root(boss).Position) task.wait(0.25)
		kamo.Character:SetAttribute("StunnedUntil", WS:GetServerTimeNow() + 1) task.wait(2.5)
		check("a stun breaks the wind-up", hp(boss) == h0, h0 - hp(boss))
	end

	-- Sukuna strikes back (Cleave: it has a target, so it does not depend on where his window's mouse is)
	for i, p in s do put(p, center + Vector3.new((i - 2.5) * 2.5, -1, -14), center) end
	put(boss, center, center + Vector3.new(0, 0, -14)) task.wait(0.8)
	local sum0 = 0 for _, p in s do sum0 += hp(p) end
	tell(boss, "cast", "Cleave", root(s[1]).Position, s[1].Character) task.wait(6)
	local sum1 = 0 for _, p in s do sum1 += hp(p) end
	check("Sukuna's Cleave hurts them", sum1 < sum0, string.format("%.0f damage in all", sum0 - sum1))
	frames("Cleave")

	-- somebody joins in the middle
	STS:AddPlayers(1)
	local late
	check("somebody joins in the middle of the round", untilTrue(40, function() for _, p in Players:GetPlayers() do if not table.find(list, p) and p:GetAttribute("DataLoaded") and root(p) then late = p return true end end return false end))
	if late then
		task.wait(1)
		check("he waits in the lobby, without a role", late:GetAttribute("Role") == nil and root(late) and root(late).Position.Z < 900, tostring(late:GetAttribute("Role")))
	end

	-- one falls
	local victim = mai or s[#s]
	Damage.Deal(boss, hum(victim), 1000, "test")
	check("a fallen sorcerer is out", untilTrue(4, function() return victim:GetAttribute("Defeated") == true end))
	check("the others are counted", untilTrue(3, function() return RS:GetAttribute("EncounterSorcerers") == #s - 1 end), RS:GetAttribute("EncounterSorcerers"))
	task.wait(4)
	local vs = ask(victim, "state")
	check("he watches somebody who is alive", type(vs) == "table" and vs.subject ~= nil and vs.subject ~= victim.Name, type(vs) == "table" and vs.subject)
	-- one leaves
	local leaver, max0 = kamo, hum(boss).MaxHealth
	tell(leaver, "leave")
	check("one leaves", untilTrue(12, function() return leaver.Parent == nil end))
	check("Sukuna's health follows", untilTrue(3, function() return hum(boss).MaxHealth < max0 end), max0 .. " > " .. hum(boss).MaxHealth)
	check("the round goes on", state() == "InMatch")

	-- Sukuna falls
	local tEnd = os.clock()
	Damage.Deal(yuki, hum(boss), 1e6, "test")
	check("Sukuna falls, the round ends", untilTrue(4, function() return state() == "Ending" end), string.format("%.1f s", os.clock() - tEnd))
	task.wait(3)
	local res = {}
	for _, p in Players:GetPlayers() do if p ~= late then local st = ask(p, "state") if type(st) == "table" and not st.results then table.insert(res, p.Name) end end end
	check("everybody sees the results", #res == 0, table.concat(res, ","))
	check("back to the lobby", untilTrue(14, lobby))
	task.wait(3)
	local bad = {}
	for _, p in Players:GetPlayers() do
		local r, h = root(p), hum(p)
		if not r or not h or h.Health ~= h.MaxHealth or h.MaxHealth ~= 100 or r.Position.Z > 900 or p:GetAttribute("Role") or p:GetAttribute("Defeated") or math.abs(p.Character:GetScale() - 1) > 0.01 or p.Character:HasTag("SukunaHalo") then table.insert(bad, p.Name) end
	end
	check("everybody is back: full health, normal size, no role", #bad == 0, table.concat(bad, ","))
	check("the arena is gone", WS:FindFirstChild("ShibuyaArena") == nil)
	check("no match id left", RS:GetAttribute("MatchId") == nil and RS:GetAttribute("EncounterSorcerers") == nil)
	local left = {}
	for _, p in Players:GetPlayers() do local st = ask(p, "state") if type(st) ~= "table" or st.wheels ~= 0 or st.fx > 0 or st.subject ~= p.Name or st.camera ~= "Custom" then table.insert(left, p.Name .. " " .. (type(st) == "table" and string.format("wheels %d fx %d subject %s camera %s", st.wheels, st.fx, tostring(st.subject), st.camera) or "?")) end end
	check("nothing is left over on the clients", #left == 0, table.concat(left, "; "))
	frames("round end")
	local after = #WS:GetDescendants()
	say(string.format("      objects in the world: %d before, %d after the round", base, after))

	-- ---- round 2: Sukuna leaves
	local now = Players:GetPlayers()
	table.sort(now, function(x, y) return x.UserId > y.UserId end)
	local second = now[1]
	event:Invoke("forceBoss", second.UserId)
	match:Invoke("force", 100, 2)
	check("a second round starts", untilTrue(45, function() return state() == "InMatch" and #bosses() == 1 end), names(bosses()))
	check("last round's Sukuna can be told apart from this one's", bosses()[1] == second, names(bosses()))
	task.wait(Config.Roles.Arrival.Length)
	untilTrue(25, function() return root(second) and not root(second).Anchored and math.abs(second.Character:GetScale() - 1.4) < 0.01 end)
	task.wait(1)
	Damage.Deal(sorcerers()[1], hum(second), hum(second).MaxHealth * 0.25, "test")
	local frac = hp(second) / hum(second).MaxHealth
	tell(second, "leave")
	check("Sukuna leaves", untilTrue(12, function() return second.Parent == nil end))
	local replaced = untilTrue(5, function() return #bosses() == 1 end)
	check("a sorcerer takes over", replaced and state() == "InMatch", names(bosses()))
	if replaced then
		local nb = bosses()[1]
		task.wait(3)
		check("he has the old one's share of health and his size", math.abs(hp(nb) / hum(nb).MaxHealth - frac) < 0.03 and math.abs(nb.Character:GetScale() - 1.4) < 0.01, string.format("%.2f of %.2f, %.2fx", hp(nb) / hum(nb).MaxHealth, frac, nb.Character:GetScale()))
	end
	match:Invoke("end", "Boss")
	check("the round can end", untilTrue(4, function() return state() == "Ending" end))
	check("and the lobby comes back", untilTrue(14, lobby))
	task.wait(3)

	-- ---- a round that breaks
	local errs = #serverErrors
	match:Invoke("break")
	match:Invoke("force", 40, 2)
	untilTrue(10, function() return state() == "Intermission" end)
	check("a broken round is survived", untilTrue(12, lobby))
	task.wait(4)
	while #serverErrors > errs do table.remove(serverErrors) end -- (that one was on purpose)
	match:Invoke("force", 12, 2)
	check("and the next one starts", untilTrue(20, function() return state() == "InMatch" end))
	check("a round that runs out of time ends by itself", untilTrue(60, lobby))
	task.wait(4)
	frames("rounds 2 to 4")
	say(string.format("      objects in the world at the end: %d", #WS:GetDescendants()))
end

local ok, err = xpcall(suite, debug.traceback)
if not ok then check("the test itself ran through", false, err) end
finish()
