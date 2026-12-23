-- ReplicatedStorage/Shared/KaiFX (ModuleScript, CLIENT) - 2026-12-22
-- Everything you SEE and HEAR of Sukuna's cuts: Dismantle (the freestyle), Cleave, and the Dismantle that ends his M1 combo.
-- Looks and sound only. The server (Services.KaiService) decides aim, damage and timing; StarterPlayerScripts.KaiClient hands its events over.
--   Cast     the freestyle on the clip's clock: his cutting hand flashes, wind and torn ground for the flips, a red lane on the floor,
--            every sound, the caster's camera, aim and the backward carry of the flips
--   Fly      one cut on its way: black, hard white rim, torn tail. It leaves thin cuts hanging in the air and a scar on the floor
--   Great    the one he hurls: the same thing the size of a truck, a net of cuts behind it, the ground heaved up on both sides
--   Hit      a cut going through somebody
--   Last / Short   the end of his M1 combo: the backflip he throws himself into, and the cut his hand rips up from the floor
--   Dash / Grab / Slice / Toss / Drop   Cleave, and the body that hangs from his fist
-- The look (user 2026-12-22, after the anime clip "These cuts"): black ink with a white edge, drawn solid meshes (MoveFX.Fire: Kai, Great,
-- Cut, Sliver; vault Assets/VFX/Slashes/slash_meshes.py), swapped like drawings, never faded. All numbers: Shared.KaiData.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Shared = script.Parent
local AnimClips = require(Shared:WaitForChild("AnimClips"))
local Fire = require(Shared:WaitForChild("FireMesh"))
local K = require(Shared:WaitForChild("CastKit"))
local SFX = require(Shared:WaitForChild("SFX"))
local Rig = require(Shared:WaitForChild("RigAnimator"))
local Clips = require(Shared:WaitForChild("SukunaClips"))
local Remotes = require(Shared:WaitForChild("Remotes"))
local Kai = require(Shared:WaitForChild("KaiData"))
local Ragdoll = require(Shared:WaitForChild("Ragdoll"))
local D, C = Kai.Dismantle, Kai.Cleave

local X = {}
local player = Players.LocalPlayer
local V = Vector3.new
local up, rng, WHITE = Vector3.yAxis, K.rng, K.WHITE
local smooth, key, along, act, star, make, part, tween = K.smooth, K.key, K.along, K.act, K.star, K.make, K.part, K.tween
-- The look is ink: a black body with a hard white edge. The drawings are Neon: at full white the edge burns out and the black drowns in
-- its glow. So they are shown at INK and only flash white-hot (HOT) for the first moment. The reds are dark for the same reason.
local INK, HOT = Color3.fromRGB(143, 143, 148), WHITE
local RED, ROSE, DARK = Color3.fromRGB(134, 8, 16), Color3.fromRGB(150, 84, 86), Color3.fromRGB(46, 4, 9)
local WIND, GREY = Color3.fromRGB(132, 132, 142), Color3.fromRGB(150, 150, 168)
local THICK = { Cut = 0.13, Sliver = 0.26, Shard = 0.15 } -- how thick a drawing is when it is 2 long

local LEAN = UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled -- phones: fewer loose pieces

local function num(a, b) return rng:NextNumber(a, b) end
local function clock() return Workspace:GetServerTimeNow() end
local function hand(arm) return arm.CFrame * V(0, -arm.Size.Y / 2, 0) end
local function eye() return Workspace.CurrentCamera.CFrame.Position end
local function rootOf(m) return m and m:FindFirstChild("HumanoidRootPart") end
local function scaleOf(m) return m and m:GetScale() or 1 end
-- a frame at p that looks at the viewer
local function facing(p, roll, near)
	local d = eye() - p
	if d.Magnitude < 0.5 then return CFrame.new(p) end
	local q = p + d.Unit * math.min(near or 0, d.Magnitude * 0.6)
	return CFrame.lookAt(q, q + d) * CFrame.Angles(0, 0, roll or 0)
end
-- a frame at p with its long axis along d, its flat side to the viewer
local function aimed(p, d, near)
	local z = eye() - p
	if near and z.Magnitude > 0.5 then p += z.Unit * math.min(near, z.Magnitude * 0.6) end
	z -= d * z:Dot(d)
	if z.Magnitude < 0.05 then z = d:Cross(math.abs(d.Y) < 0.9 and up or Vector3.xAxis) end
	z = z.Unit
	return CFrame.fromMatrix(p, d, z:Cross(d), z)
end
-- a cut is a sheet: from straight behind it would be one thin line. It turns a little round its own length, towards whoever looks at it
local function toward(cf, most)
	local v = cf:VectorToObjectSpace(eye() - cf.Position)
	local a = math.clamp(math.atan2(v.Z, math.abs(v.Y) + 1e-3), -most, most)
	return cf * CFrame.Angles(v.Y < 0 and -a or a, 0, 0)
end

local function gust(cf, a, b, life, o)
	o = o or {}
	o.color = o.color or WIND
	return K.gust(cf, a, b, life, o)
end

-- Everything drawn is redrawn at most 40 times a second (it is hand-drawn anyway): changing the size of a mesh costs a lot
local BEAT = 1 / 40
local function steps(x, n) return math.ceil(x * n) / n end

-- one drawn stroke: snaps to full length, holds, thins away. turn = a direction in the world, or a roll in the viewer's plane.
-- o = { near, delay, hold, cool, flash } cool = its white edge turns red after that many seconds, flash = seconds it is white-hot
local function stroke(set, place, turn, len, thick, life, color, o)
	o = o or {}
	local h = Fire.New(set, HOT)
	local kind, delay, hold, thin = rng:NextInteger(1, h.set.n), o.delay or 0, o.hold or 0.35, THICK[set]
	local last = -1
	return act(life + delay, function(t)
		t -= delay
		if t < 0 or t - last < BEAT then return end
		last = t
		local x = t / life
		local p = typeof(place) == "function" and place(t) or place
		local w = x < hold and 1 or (1 - (x - hold) / (1 - hold)) ^ 1.3
		local l = len / 2 * math.min(1, 0.55 + t * 14)
		local y = thin and math.max(thick * w / thin, 0.01) or l * w
		h:Tint(t < (o.flash or 0.03) and HOT or o.cool and color:Lerp(RED, smooth((t - o.cool) / 0.22)) or color)
		h:Show(kind, typeof(turn) == "number" and facing(p, turn, o.near) or aimed(p, turn, o.near), V(l, y, thin and y or 1))
	end, function() h:Destroy() end)
end

-- a cut that stays: it snaps open, thins to a hair, hangs there and flares up once more when everything falls apart (after stay seconds)
local function thread(place, roll, len, thick, stay, near)
	local h, kind, last = Fire.New("Cut", HOT), rng:NextInteger(1, 4), -1
	return act(stay + 0.2, function(t)
		if t - last < BEAT then return end
		last = t
		local w = t < 0.05 and 1 or t < stay and 0.2 + 0.8 * math.exp(-(t - 0.05) * 15) or 1.2 * (1 - (t - stay) / 0.2) ^ 1.5
		h:Tint((t < 0.03 or t >= stay and t < stay + 0.04) and HOT or t < stay and INK:Lerp(RED, smooth((t - 0.12) / 0.2)) or RED)
		h:Show(kind, facing(place(), roll, near), V(len / 2 * math.min(1, 0.6 + t * 9), math.max(thick * w / THICK.Cut, 0.01), 1))
	end, function() h:Destroy() end)
end

-- black splinters with a white edge flying out of a point. o = { dir, spread, speed, life, len, thick, drag, g, from, set, color }
local function spray(at, n, o)
	local list = {}
	for i = 1, n do
		local d = rng:NextUnitVector()
		if o.dir then d = (o.dir * (1 - o.spread) + d * o.spread).Unit end
		list[i] = { h = Fire.New(o.set or "Sliver", o.color or INK), kind = i, at = at + d * (o.from or 0), v = d * o.speed * num(0.4, 1), life = o.life * num(0.6, 1), len = o.len * num(0.45, 1.3), d = d }
	end
	local last = 0
	return act(o.life, function(t)
		local dt = t - last
		if last > 0 and dt < BEAT then return end
		last = t
		for _, p in list do
			local x = t / p.life
			if x >= 1 then
				p.h:Hide()
				continue
			end
			p.v = p.v * math.exp(-(o.drag or 3) * dt) + up * (o.g or 0) * dt
			p.at += p.v * dt
			if p.v.Magnitude > 1 then p.d = p.v.Unit end
			local k = (1 - x) ^ 0.6
			local y = math.max((o.thick or p.len * 0.13) * k / THICK[o.set or "Sliver"], 0.01)
			p.h:Show(p.kind, aimed(p.at, p.d), V(p.len / 2 * k, y, y))
		end
	end, function() for _, p in list do p.h:Destroy() end end)
end

-- a cut left in a surface: x runs along it, z out of the surface. White-hot, then red, then it closes
local function wound(cf, long, wide, life, delay)
	local h, kind, last = Fire.New("Cut"), rng:NextInteger(1, 4), -1
	return act(life + (delay or 0), function(t)
		t -= delay or 0
		if t < 0 or t - last < BEAT then return end
		last = t
		local k = steps((1 - (1 - math.min(1, t / 0.06)) ^ 3) * (1 - smooth((t - life * 0.5) / (life * 0.5))), 10)
		h:Tint(t < 0.07 and HOT or INK:Lerp(RED, smooth((t - 0.15) / 0.35)):Lerp(DARK, smooth((t - 0.7) / 0.9)))
		h:Show(kind, cf, V(long / 2, math.max(wide * k / THICK.Cut, 0.02), 0.6))
	end, function() h:Destroy() end)
end
local function scar(a, b, wide, life, delay)
	local d = b - a
	if d.Magnitude < 0.4 then return end
	return wound(CFrame.fromMatrix((a + b) / 2 + up * 0.06, d.Unit, d.Unit:Cross(up).Unit), d.Magnitude * num(1.08, 1.24), wide, life, delay)
end
-- the end of a cut on a wall
local function bite(at, n, axis, len, s)
	local a = axis - n * axis:Dot(n)
	if a.Magnitude > 0.1 then
		a = a.Unit
		wound(CFrame.fromMatrix(at + n * 0.08, a, n:Cross(a)), len, 0.42 * s, 2)
	end
	spray(at + n * 0.3, 6, { dir = n, spread = 0.55, speed = 30 * s, life = 0.55, len = 1.5 * s, g = -46 })
	star(at + n * 0.4, 3.4 * s, 0.16, WHITE, { near = 0.6 })
end
-- the floor breaks up along a cut: a slab in the colour of the floor heaves up, its cut edge glows and cools, then it sinks back
local function heave(at, hit, dir, sign, s)
	local floor = hit.Instance
	local color = floor:IsA("BasePart") and floor ~= Workspace.Terrain and floor.Color or GREY
	local size = V(num(1.5, 3.6), num(0.5, 1.3), num(2, 4.4)) * s
	local rest = CFrame.lookAt(at, at + dir) * CFrame.Angles(num(-0.25, 0.25), num(-0.4, 0.4), -sign * num(0.45, 1.05))
	local p = part(size, rest - up * 3 * s, color:Lerp(Color3.fromRGB(56, 52, 62), 0.3), 0, Enum.Material.Slate)
	local face = part(V(0.13 * s, 0.13 * s, size.Z * 1.01), rest, WHITE, 0)
	p.Name, face.Name = "KaiSlab", "KaiSlab"
	local off = CFrame.new(-sign * size.X / 2, size.Y / 2, 0)
	act(2, function(t)
		local cf = rest + up * s * (0.12 - 3 * (1 - math.min(1, t / 0.1)) ^ 2 - 4.5 * smooth((t - 1.15) / 0.8))
		p.CFrame, face.CFrame = cf, cf * off
		face.Color = t < 0.06 and HOT or INK:Lerp(RED, smooth((t - 0.06) / 0.3)):Lerp(DARK, smooth((t - 0.5) / 0.6))
	end, function()
		p:Destroy()
		face:Destroy()
	end)
end

-- ------------------------------------------------------------ sound and shake
local function layer(set, name, where, skip, vol)
	local L = set.Sound[name]
	return L and K.layer(L, "Kai_" .. name, where, skip, vol) or nil
end
K.preload(D.Sound)
K.preload(C.Sound)
K.preload({ D.HitSound })
do
	local rows = {}
	for _, r in D.Slash do table.insert(rows, { Id = "rbxassetid://" .. r[1] }) end
	K.preload(rows)
end
local lastSlash = 0
local function slashSound(where, vol, speed)
	local i = rng:NextInteger(1, #D.Slash)
	if i == lastSlash then i = i % #D.Slash + 1 end
	lastSlash = i
	local r = D.Slash[i]
	return K.layer({ Id = "rbxassetid://" .. r[1], Volume = D.SlashVolume * (vol or 1) * 430 / r[2] / 2.4, Length = 1, Fade = 0.35, Speed = (speed or 1) * num(0.95, 1.06), Near = 30, Range = 380 }, "Kai_slash", where)
end

local amp, untilT, bound = 0, 0, false
local function shake(at, strength, time, radius)
	local r = rootOf(player.Character)
	if not r or GuiService.ReducedMotionEnabled then return end
	local k = 1 - (r.Position - at).Magnitude / radius
	if k <= 0 then return end
	amp = math.max(amp, strength * (0.25 + 0.75 * k))
	untilT = math.max(untilT, os.clock() + time)
	if bound then return end
	bound = true
	RunService:BindToRenderStep("KaiShake", Enum.RenderPriority.Camera.Value + 2, function()
		local left = untilT - os.clock()
		if left <= 0 then
			RunService:UnbindFromRenderStep("KaiShake")
			bound, amp = false, 0
			return
		end
		local a = amp * math.min(1, left / 0.2)
		local cam = Workspace.CurrentCamera
		cam.CFrame *= CFrame.Angles(math.rad((math.random() - 0.5) * a), math.rad((math.random() - 0.5) * a), 0)
	end)
end

-- impact frames (the whole picture turns to ink). Never two at once: they would add up to wild colours. calm = seconds since the last one
-- before this one may show (small hits: nobody gets strobed by a barrage)
local inkedAt = -9
local function ink(list, calm)
	local now, total = os.clock(), 0
	if now < inkedAt + (calm or 0.03) then return end
	for _, f in list do total += f[2] end
	inkedAt = now + total
	K.ink(list)
end

-- ------------------------------------------------------------ one cut on its way
-- d = { origin, dir, range, full = range without a wall, speed, t0 = server time it left, scale, roll, half = half its length }
function X.Fly(d)
	local s, dir, O = d.scale, d.dir, d.origin
	local basis = CFrame.lookAt(O, O + dir) * CFrame.Angles(0, 0, math.rad(d.roll or 0))
	local axis, normal = basis.RightVector, basis.UpVector
	local half, flight = (d.half or 5) * s, d.range / d.speed
	local mid = O + dir * d.range / 2
	local gap = math.min(K.eye(O), K.eye(mid), K.eye(O + dir * d.range))
	if gap > 420 then return end
	local near, close = gap < 230, gap < 120 and not LEAN
	local rp = K.params()
	local h, off = Fire.New("Kai", HOT), rng:NextInteger(0, 2)
	local lamp, light
	if near and not d.side then
		lamp = part(Vector3.one * 0.05, basis, WHITE, 1)
		lamp.Name = "KaiLight"
		light = make("PointLight", { Color = WHITE, Range = 13 * s, Brightness = 1.1, Shadows = false }, lamp)
	end
	local lineAt, scarAt, chipAt = 5 * s, 3.5 * s, 9 * s
	local loop, ended
	loop = act(flight + 1.4, function()
		local t = math.max(0, clock() - d.t0)
		local over = t - flight
		if over > 0.3 then
			loop.dead = true
			return
		end
		local z = math.min(d.range, t * d.speed)
		local p = O + dir * z
		local far = steps(math.clamp(K.eye(p) * 0.012, 1, 2.4), 6) -- drawn heavier when it is far off
		local cf = basis.Rotation + p
		if over < 0 then
			local g = key(t, { 0, 0.4, 0.05, 1.14, 0.11, 1 })
			h:Tint(t < 0.045 and HOT or INK)
			h:Show(t < 0.045 and 1 or 2 + (math.floor(t * 20) + off) % 3, toward(cf, 0.62), V(half * g, half * 0.9 * far, half * 0.8 * g))
		else
			local x = over / 0.3
			h:Show(x < 0.35 and 5 or 6, toward(cf + dir * 2.5 * x * s, 0.62), V(half * (1 + 0.12 * x), math.max(half * 0.9 * far * (1 - x), 0.02), half * (0.8 + 0.4 * x)))
			if not ended then
				ended = true
				if near and d.range < (d.full or d.range) - 0.5 then
					local hit = Workspace:Raycast(O, dir * (d.range + 3), rp)
					if hit then bite(hit.Position, hit.Normal, axis, half * 1.7, s) end
				elseif near then
					spray(p, close and 6 or 3, { dir = dir, spread = 0.5, speed = 30 * s, life = 0.5, len = 1.8 * s, g = -12 })
				end
			end
		end
		if lamp then
			lamp.Position = p
			light.Brightness = 1.1 * (over < 0 and 1 or math.max(0, 1 - over / 0.12))
		end
		if not near then return end
		while lineAt < z do -- thin cuts stay hanging in the air behind it, all the same way round
			stroke("Cut", O + dir * lineAt + normal * num(-1.3, 1.3) * s, axis, 2 * half * num(0.55, 1.05), num(0.12, 0.24) * s * far, num(0.16, 0.32), rng:NextNumber() < 0.25 and ROSE or INK, { hold = 0.3 })
			lineAt += (close and 8 or 17) * s
		end
		while chipAt < z do
			spray(O + dir * chipAt, close and 2 or 1, { dir = dir, spread = 0.6, speed = 26 * s, life = 0.45, len = 1.3 * s, g = -20, from = half * 0.5 })
			chipAt += 15 * s
		end
		while scarAt < z do -- the floor under it is cut too
			local next = math.min(d.range, scarAt + 13)
			local a, b = K.floor(O + dir * scarAt, rp, 9 * s), K.floor(O + dir * next, rp, 9 * s)
			if a and b and math.abs(a.Y - b.Y) < 3 then scar(a, b, num(0.24, 0.44) * s, num(1, 1.5)) end
			scarAt += 13
		end
	end, function()
		h:Destroy()
		if lamp then lamp:Destroy() end
	end)
end

-- the moment it leaves the hand
function X.Flash(at, dir, roll, s, big)
	local axis = CFrame.lookAt(at, at + dir) * CFrame.Angles(0, 0, math.rad(roll))
	star(at + dir * 0.7 * s, (big and 9 or 3.6) * s, big and 0.26 or 0.15, WHITE, { near = 1.2 * s })
	for _ = 1, big and 12 or 4 do
		local v = (dir * num(0.4, 1) + axis.RightVector * num(-1.1, 1.1) + axis.UpVector * num(-0.25, 0.25)).Unit
		local len = num(2.4, 5.2) * s * (big and 1.7 or 1)
		stroke("Shard", at + v * (len / 2 + 0.6 * s), v, len, num(0.1, 0.22) * s * (big and 1.6 or 1), big and 0.24 or 0.13, INK, { hold = 0.4 })
	end
end

-- ------------------------------------------------------------ backflips (Dismantle's two, and the one that ends his M1 combo)
-- A flip really carries him backwards, never off an edge. now() = seconds on his clock, windows = { { from, to, studs / s } },
-- ahead() = the way he faces; hold = a direction his body keeps while he is in the air (nil: somebody else turns him). Returns stop()
local function carry(root, s, rp, now, windows, ahead, hold)
	local grip = make("Attachment", { Name = "KaiHop" }, root)
	local push = make("LinearVelocity", { Name = "KaiHop", Attachment0 = grip, Enabled = false, MaxForce = math.huge, RelativeTo = Enum.ActuatorRelativeTo.World,
		VelocityConstraintMode = Enum.VelocityConstraintMode.Plane, PrimaryTangentAxis = Vector3.xAxis, SecondaryTangentAxis = Vector3.zAxis }, root)
	local turn = hold and make("AlignOrientation", { Name = "KaiHop", Mode = Enum.OrientationAlignmentMode.OneAttachment, Attachment0 = grip, Enabled = false, RigidityEnabled = true,
		CFrame = CFrame.lookAt(Vector3.zero, hold) }, root)
	local loop = RunService.PreSimulation:Connect(function()
		local t, v = now(), nil
		for _, w in windows do
			if t >= w[1] and t < w[2] then
				local back, x = -ahead(), (t - w[1]) / (w[2] - w[1])
				local ground = K.floor(root.Position + back * 2.4 * s - up * 2 * s, rp, 8 * s) -- never off an edge
				v = ground and back * w[3] * s * math.min(1, x / 0.12, (1 - x) / 0.2) or Vector3.zero
			end
		end
		push.Enabled = v ~= nil
		if turn then turn.Enabled = v ~= nil end
		if v then push.PlaneVelocity = Vector2.new(v.X, v.Z) end
	end)
	return function()
		loop:Disconnect()
		for _, x in { push, turn or push, grip } do x:Destroy() end
	end
end
-- what it does to the place: wind torn off the floor, a ring of it round him, skid marks where he comes down. later(t, fn) = on his clock
local function tumble(root, legs, s, rp, later, from, to, high)
	later(from, function()
		local at = K.floor(root.Position, rp, 9 * s)
		if at then gust(CFrame.new(at + up * 0.25), 1.3 * s, 6.5 * s, 0.42, { clear = 0.35 }) end
		spray(root.Position - up * 2.6 * s, 4, { dir = up, spread = 0.7, speed = 22 * s, life = 0.5, len = 1.1 * s, g = -50 })
	end)
	later(from + 0.12, function()
		gust(along(root.Position + up * high * s, root.CFrame.RightVector, up), 1.8 * s, 5.2 * s, 0.36, { clear = 0.4, spin = -5 })
	end)
	later(to, function()
		local feet = {}
		for k, leg in legs do feet[k] = K.floor(leg.CFrame * V(0, -leg.Size.Y / 2, 0), rp, 3 * s) end
		local at = K.floor(root.Position, rp, 9 * s)
		if at then gust(CFrame.new(at + up * 0.25), 1.6 * s, 7.5 * s, 0.4, { clear = 0.3 }) end
		shake(root.Position, 0.6, 0.14, 45)
		task.delay(0.16, function()
			for k, leg in legs do
				local b = leg.Parent and K.floor(leg.CFrame * V(0, -leg.Size.Y / 2, 0), rp, 3 * s)
				if feet[k] and b then scar(feet[k] + (feet[k] - b) * 0.4, b, 0.26 * s, 1.3) end
			end
		end)
	end)
end

-- ------------------------------------------------------------ the last hit of his M1 combo
-- the swing: one drawn crescent that whips up through his front, from the floor to over his head
local function rip(root, dir, s)
	local h, last = Fire.New("Kai", HOT), -1
	act(0.21, function(t)
		if t - last < BEAT then return end
		last = t
		local x, w = math.min(1, t / 0.11), t < 0.11 and 1 or (1 - (t - 0.11) / 0.1) ^ 1.3
		local at = root.Position + up * 0.5 * s - root.CFrame.RightVector * 1.1 * s
		h:Tint(t < 0.03 and HOT or INK)
		h:Show(t < 0.03 and 1 or t < 0.11 and 3 or 5, toward(CFrame.lookAt(at, at + dir) * CFrame.Angles(math.rad(-66 + 156 * (1 - (1 - x) ^ 2)), 0, 0) * CFrame.new(0, 0, -2.6 * s) * CFrame.Angles(0, 0, math.pi / 2), 0.9),
			V(3 * s * math.min(1, 0.5 + t * 9), math.max(2.6 * s * w, 0.02), 2.5 * s))
	end, function() h:Destroy() end)
end
-- the body's side of it, on the clip's own clock (a hit-stop holds this too). Call it right after the clip was started
function X.Last(c, clip)
	local root, hum, anim = rootOf(c), c:FindFirstChildOfClass("Humanoid"), Rig.For(c)
	local a = anim and anim.action
	if not root or not hum or not a or a.clip ~= clip then return end
	local s, own, M, rp, dir = scaleOf(c), c == player.Character, Kai.M1, K.params(), K.flat(root.CFrame.LookVector)
	local list, stop = {}, nil
	local function later(t, fn) table.insert(list, { t, fn }) end
	if K.eye(root.Position) < 200 then
		tumble(root, { c:FindFirstChild("Left Leg"), c:FindFirstChild("Right Leg") }, s, rp, later, M.Flip[1], M.Land, 2.4)
		later(M.Flip[1], function() layer(D, "flip", root, 0, 0.8) end)
		later(M.Land, function() layer(D, "land", root, 0, 0.8) end)
		later(M.Rip, function()
			rip(root, dir, s)
			local p, q = K.floor(root.Position + dir * 0.8 * s, rp, 9 * s), K.floor(root.Position + dir * 3.8 * s, rp, 9 * s)
			if p and q and math.abs(p.Y - q.Y) < 2 then scar(p, q, 0.4 * s, 1.3) end
			if q then spray(q, 5, { dir = (dir + up * 1.4).Unit, spread = 0.45, speed = 36 * s, life = 0.5, len = 1.3 * s, g = -50 }) end
		end)
		table.sort(list, function(p, q) return p[1] < q[1] end)
	end
	if own then
		stop = carry(root, s, rp, function() return a.t end, { M.Flip }, function() return a.stopUntil and os.clock() < a.stopUntil and dir * 0.1 or dir end, dir)
	end
	local loop
	loop = act(clip.length + 1, function()
		if anim.action ~= a or a.stopping or not root.Parent then
			loop.dead = true
			return
		end
		while list[1] and a.t >= list[1][1] do table.remove(list, 1)[2]() end
		if a.t < M.Flip[2] then return end
		if stop then stop() end
		stop = nil
		if own and hum.MoveDirection.Magnitude > 0.1 or not own and (root.AssemblyLinearVelocity * V(1, 0, 1)).Magnitude > 5 then anim:Stop(0.25) end -- he walks on out of the landing
	end, function() if stop then stop() end end)
end
-- the cut, the moment it leaves his hand
function X.Short(c)
	local r = rootOf(c)
	if not r then return end
	local s, M, dir = scaleOf(c), Kai.M1, K.flat(r.CFrame.LookVector)
	X.Flash(hand(c:FindFirstChild("Left Arm") or r), dir, M.Roll, s)
	slashSound(r, 1)
	X.Fly({ origin = r.Position + up * 0.9 * s, dir = dir, range = Kai.Reach(c, r.Position, dir, M.Range), full = M.Range, speed = M.Speed, t0 = clock(), scale = s, roll = M.Roll, half = M.Half })
end

-- ------------------------------------------------------------ the big one
function X.Great(d)
	local s, dir, O = d.scale, d.dir, d.origin
	local basis = CFrame.lookAt(O, O + dir) * CFrame.Angles(0, 0, math.rad(d.roll or 0))
	local axis, normal, side = basis.RightVector, basis.UpVector, dir:Cross(up).Unit
	local half, flight = (d.half or 9.5) * s, d.range / d.speed
	local rel = eye() - O
	local gap = (rel - dir * math.clamp(rel:Dot(dir), 0, d.range)).Magnitude
	if gap > 650 then return end
	local near, close = gap < 260, gap < 140 and not LEAN
	local rp = K.params()
	local h, off = Fire.New("Great", HOT), rng:NextInteger(0, 3)
	local lamp = part(Vector3.one * 0.05, basis, WHITE, 1)
	lamp.Name = "KaiLight"
	local light = make("PointLight", { Color = WHITE, Range = 32 * s, Brightness = 0, Shadows = false }, lamp)
	local travel = layer(D, "travel", lamp)
	local netAt, scarAt, slabAt, windAt, ringAt, chipAt = 7 * s, 3 * s, 7 * s, 12 * s, 26 * s, 8 * s
	local loop, ended
	loop = act(flight + 1.6, function()
		local t = math.max(0, clock() - d.t0)
		local over = t - flight
		if over > 0.5 then
			loop.dead = true
			return
		end
		local z = math.min(d.range, t * d.speed)
		local p = O + dir * z
		local far = steps(math.clamp(K.eye(p) * 0.011, 1, 2.6), 6)
		local cf = basis.Rotation + p
		if over < 0 then
			local g = key(t, { 0, 0.3, 0.06, 1.22, 0.15, 1 })
			h:Tint(t < 0.06 and HOT or INK)
			h:Show(t < 0.06 and 1 or 2 + (math.floor(t * 18) + off) % 4, toward(cf, 0.5), V(half * g, half * far, half * 0.95 * g))
		else -- it breaks into slivers
			local x = over / 0.5
			h:Show(x < 0.4 and 6 or 7, toward(cf + dir * 5 * x * s, 0.5), V(half * (1 + 0.16 * x), math.max(half * far * (1 - x) ^ 0.8, 0.02), half * (0.95 + 0.5 * x)))
			if not ended then
				ended = true
				local wall = d.range < (d.full or d.range) - 0.5 and Workspace:Raycast(O, dir * (d.range + 4), rp)
				if wall then
					bite(wall.Position, wall.Normal, axis, half * 1.8, 2 * s)
					shake(wall.Position, 1.6, 0.3, 90)
				end
				if near then spray(p, close and 16 or 7, { dir = wall and wall.Normal or dir, spread = 0.6, speed = 46 * s, life = 0.8, len = 3 * s, g = -22 }) end
			end
		end
		lamp.Position = p
		light.Brightness = (t < 0.12 or d.side) and 0 or 1.5 * (over < 0 and 1 or math.max(0, 1 - over / 0.2)) -- the ink frames want a dark floor
		if not near then return end
		while netAt < z do -- the air behind it is cut to ribbons: two ways, never evenly
			local at = O + dir * netAt
			for j = 1, close and 5 or 2 do
				local long, across = axis, normal
				if j % 2 == 0 then long, across = normal, axis end
				stroke("Cut", at + across * num(-0.85, 0.85) * half * (j % 2 == 0 and 1 or 0.5) + dir * num(-4, 4) * s, long, half * num(0.9, 2), num(0.16, 0.4) * s * far, num(0.3, 0.62),
					rng:NextNumber() < 0.2 and ROSE or INK, { delay = num(0, 0.07), hold = 0.45 })
			end
			netAt += (close and 10 or 24) * s
		end
		while chipAt < z do
			spray(O + dir * chipAt + axis * num(-0.8, 0.8) * half, close and 3 or 1, { dir = (dir + up * 0.3).Unit, spread = 0.6, speed = 50 * s, life = 0.7, len = 2.4 * s, g = -30 })
			chipAt += 11 * s
		end
		while ringAt < z do
			gust(along(O + dir * ringAt, dir, up), 3 * s, 11 * s, 0.36, { clear = 0.45 })
			ringAt += 34 * s
		end
		while scarAt < z do
			local next = math.min(d.range, scarAt + 15)
			local a, b = K.floor(O + dir * scarAt, rp, 10 * s), K.floor(O + dir * next, rp, 10 * s)
			if a and b and math.abs(a.Y - b.Y) < 5 then scar(a, b, num(1.3, 2.1) * s * (1 - 0.35 * scarAt / d.range), 2.4) end
			scarAt += 15
		end
		if not close then return end
		while slabAt < z and slabAt < 105 do
			for sign = -1, 1, 2 do
				local at, hit = K.floor(O + dir * (slabAt + num(-2.5, 2.5)) + side * sign * num(1.3, 4.6) * s, rp, 10 * s)
				if at then heave(at, hit, dir, sign, s) end
			end
			slabAt += 8 * s
		end
		while windAt < z do
			local at = K.floor(O + dir * windAt, rp, 10 * s)
			if at then gust(CFrame.new(at + up * 0.25), 3 * s, 11 * s, 0.5, { clear = 0.55 }) end
			windAt += 26 * s
		end
	end, function()
		h:Destroy()
		tween(light, 0.1, { Brightness = 0 })
		task.delay(travel and 0.4 or 0.15, function() lamp:Destroy() end)
	end)
end

-- ------------------------------------------------------------ a cut going through somebody
-- d = { pos, victim, dir, roll, great, size }
function X.Hit(d, s)
	if not d.pos or not d.dir or K.eye(d.pos) > 260 then return end
	local r = rootOf(d.victim)
	local function heart() return r and r.Parent and r.Position or d.pos end
	local axis = (CFrame.lookAt(Vector3.zero, d.dir) * CFrame.Angles(0, 0, math.rad(d.roll or 0))).RightVector
	local great = d.great
	stroke("Cut", heart, axis, (great and 19 or 10) * s, (great and 1.5 or 0.72) * s, great and 0.55 or 0.36, INK, { near = 1.3 * s, hold = 0.45, cool = 0.1 })
	stroke("Slash", heart, num(0, 3), (great and 11 or 5.5) * s, 0, 0.3, RED, { near = 1.8 * s, delay = 0.04, hold = 0.5 })
	spray(heart(), great and 12 or 5, { dir = d.dir, spread = 0.6, speed = (great and 46 or 28) * s, life = 0.5, len = (great and 2.4 or 1.4) * s, g = -36 })
	if r and d.victim then
		local body = make("Highlight", { Name = "KaiHit", Adornee = d.victim, FillColor = WHITE, FillTransparency = 0.05, OutlineColor = Color3.new(), OutlineTransparency = 0, DepthMode = Enum.HighlightDepthMode.Occluded }, K.bin())
		task.delay(0.05, function() body.FillColor, body.OutlineColor = Color3.new(), WHITE end)
		task.delay(0.09, function()
			body.FillColor, body.FillTransparency, body.OutlineTransparency = RED, 0.45, 1
			tween(body, 0.22, { FillTransparency = 1 })
		end)
		task.delay(0.34, function() body:Destroy() end)
	end
	K.layer(D.HitSound, "Kai_hit", r or d.pos, 0, great and 1.5 or 1)
	local anim = d.victim and Rig.For(d.victim)
	if anim and not anim.suspended then
		if great then
			anim:Play(AnimClips.HeavyHit)
		else -- a small cut only jerks him, whatever he is doing right now
			local side = math.cos(math.rad(d.roll or 0)) * (rng:NextNumber() < 0.5 and -1 or 1)
			anim:Kick({ root = V(-7, 20 * side, 6 * side), neck = V(-12, -16 * side, 8 * side), rarm = V(num(-10, 26), 0, num(8, 26)), larm = V(num(-10, 26), 0, -num(8, 26)) }, 260)
		end
	end
	if great then
		star(heart, 7 * s, 0.2, WHITE, { near = 2 * s })
		for i = 1, 5 do stroke("Slash", function() return heart() + V(num(-1, 1), num(-1.5, 1.5), 0) end, num(0, 3), num(5, 11) * s, 0, num(0.35, 0.6), RED, { near = num(1.2, 2.4) * s, delay = 0.04 + 0.025 * i, hold = 0.5 }) end
	end
	shake(d.pos, great and 1.4 or 0.3, great and 0.28 or 0.12, great and 70 or 40)
	if d.victim and d.victim == player.Character then ink(great and { { "white", 0.04 }, { "black", 0.05 } } or { { "black", 0.034 } }, great and 0.25 or 1.8) end
end

-- ------------------------------------------------------------ the freestyle
-- he turns to the mouse the whole time (only left / right counts); the server gets flat directions
local function aimAt(c, root)
	local cam = Workspace.CurrentCamera
	if UserInputService.MouseBehavior == Enum.MouseBehavior.LockCenter then return K.flat(cam.CFrame.LookVector) end
	local mouse = UserInputService.MouseEnabled and (not UserInputService.TouchEnabled or UserInputService.PreferredInput == Enum.PreferredInput.KeyboardAndMouse)
	local at = mouse and UserInputService:GetMouseLocation() or cam.ViewportSize / 2
	local ray = cam:ViewportPointToRay(at.X, at.Y)
	local rp = RaycastParams.new()
	rp.FilterDescendantsInstances = { c, K.bin() }
	local hit = Workspace:Raycast(ray.Origin, ray.Direction * 300, rp)
	local want = ((hit and hit.Position or ray.Origin + ray.Direction * 120) - root.Position) * V(1, 0, 1)
	if want.Magnitude < 5 * scaleOf(c) then want = ray.Direction * V(1, 0, 1) end
	return want.Magnitude > 0.05 and want.Unit or nil
end

-- "DISMANTLE": his voice and a speech bubble beside his head
local function callout(c, late)
	local head = c:FindFirstChild("Head")
	local gui = player:FindFirstChildOfClass("PlayerGui")
	if not head or not gui then return function() end end
	local voice = K.layer(D.Voice, "Kai_voice", head, late)
	local ink, paper = Color3.fromRGB(6, 4, 8), Color3.fromRGB(255, 252, 241)
	local screen = make("ScreenGui", { Name = "DismantleCallout", IgnoreGuiInset = true, ResetOnSpawn = false, DisplayOrder = 18, Enabled = false }, gui)
	local board = make("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(136, 40), BackgroundColor3 = paper, BorderSizePixel = 0 }, screen)
	make("UIStroke", { Thickness = 2, Color = ink }, board)
	local tail = make("Frame", { BorderSizePixel = 0, Size = UDim2.fromOffset(16, 16), Rotation = 35, BackgroundColor3 = paper }, board)
	make("TextLabel", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Font = Enum.Font.GothamBlack, TextSize = 19, TextColor3 = ink, Text = "DISMANTLE" }, board)
	local grow = make("UIScale", { Scale = 0.58 }, board)
	local s, shut = scaleOf(c), false
	local loop = act(math.max(0.05, 1 - late), function(t)
		t += late
		if not head.Parent then return end
		local cam = Workspace.CurrentCamera
		local p, seen = cam:WorldToViewportPoint(head.Position)
		local view = cam.ViewportSize
		screen.Enabled = t > 0.19 and seen and p.Z < 78
		if not screen.Enabled then return end
		if t < 0.88 then
			grow.Scale = key(t, { 0.19, 0.58, 0.27, 1.08, 0.31, 1 })
		elseif not shut then
			shut = true
			tween(grow, 0.11, { Scale = 0.02 })
		end
		local unit = s * view.Y / (2 * math.tan(math.rad(cam.FieldOfView) / 2) * math.max(1, p.Z))
		local off = 80 + math.clamp(unit * 1.05, 14, 115)
		local left = p.X > off + 75
		tail.Position = UDim2.new(left and 1 or 0, left and -24 or 8, 1, -11)
		board.Rotation = left and -3 or 3
		board.Position = UDim2.fromOffset(math.clamp(p.X + (left and -off or off), 74, math.max(74, view.X - 74)), math.max(34, p.Y - math.min(90, unit * 0.88) - 13))
	end, function() screen:Destroy() end)
	return function()
		loop.dead = true
		K.hush(voice, 0.08)
	end
end

-- d = { dir, t0, scale, fan }. Returns stop(cancelled)
function X.Cast(c, d)
	local root = rootOf(c)
	local hum = c:FindFirstChildOfClass("Humanoid")
	if not root or not hum then return function() end end
	local left, right = c:FindFirstChild("Left Arm") or root, c:FindFirstChild("Right Arm") or root
	local legs = { c:FindFirstChild("Left Leg"), c:FindFirstChild("Right Leg") }
	local s, own = d.scale or scaleOf(c), c == player.Character
	local dist = K.eye(root.Position)
	local near, close = dist < 260, dist < 130 and not LEAN
	local alive, sounds, rp = true, {}, K.params()
	local last = D.Cuts[#D.Cuts].t
	local function T() return clock() - d.t0 end
	local function later(t, fn)
		local w = t - T()
		if w < -0.2 then return end -- long past: this client only just heard of it
		task.delay(math.max(0, w), function() if alive and root.Parent then fn() end end)
	end
	local function play(name, at, where, vol)
		later(at, function() table.insert(sounds, layer(D, name, where or root, math.max(0, T() - at), vol)) end)
	end
	if near then Fire.Warm({ Kai = 1, Cut = 5, Sliver = 5, Great = 1, Shard = 4, Star = 2, Wind = 2 }) end
	local quiet = T() < D.Voice.Length - 0.1 and callout(c, math.max(0, T())) or function() end

	-- the lane: two thin red lines and a breath of red between them. It turns with him, flickers with every cut, opens for the big one
	local lane = {}
	local flare, wide = 0, 0
	local ways = d.fan and { 0, d.fan, -d.fan } or { 0 }
	if near then
		for i = 1, 3 * #ways do
			lane[i] = part(V(0.1, 0.045, D.Range), root.CFrame, RED, 1)
			lane[i].Name = "KaiLane"
		end
	end
	local rim = make("Highlight", { Name = "KaiRim", Adornee = c, FillTransparency = 1, OutlineColor = Color3.fromRGB(255, 40, 56), OutlineTransparency = 0.35, DepthMode = Enum.HighlightDepthMode.Occluded }, K.bin())

	-- the caster: aim, and the flips really carry him backwards (never off an edge)
	local aim
	local function letGo() -- of the controls: aim and flips
		if not aim or aim.free then return end
		aim.free = true
		RunService:UnbindFromRenderStep("KaiAim")
		aim.stop()
	end
	if own then
		aim = { dir = K.flat(root.CFrame.LookVector), sent = d.dir, at = 0 }
		hum.AutoRotate = false
		RunService:BindToRenderStep("KaiAim", Enum.RenderPriority.Camera.Value + 3, function(dt)
			local t = T()
			if not alive or not root.Parent or hum.Health <= 0 or t > last + 0.05 then return letGo() end
			local want = aimAt(c, root) or aim.dir
			local cur, goal = math.atan2(-aim.dir.X, -aim.dir.Z), math.atan2(-want.X, -want.Z)
			cur += ((goal - cur + math.pi) % (2 * math.pi) - math.pi) * (1 - math.exp(-dt * D.AimTurn))
			aim.dir = V(-math.sin(cur), 0, -math.cos(cur))
			root.CFrame = CFrame.lookAt(root.Position, root.Position + aim.dir)
			root.AssemblyAngularVelocity = Vector3.zero
			if os.clock() - aim.at >= D.AimSend and aim.dir:Dot(aim.sent) < 0.99997 then
				aim.at, aim.sent = os.clock(), aim.dir
				Remotes.Get("KaiAim"):FireServer(aim.dir)
			end
		end)
		aim.stop = carry(root, s, rp, T, D.Hop, function() return aim.dir end)
	end

	-- sound
	play("bed", D.BedAt)
	for _, w in D.Hop do
		play("flip", w[1])
		play("land", w[2])
	end
	play("heave", D.Grip + 0.14)
	play("strain", last - 0.62)

	-- every cut, at the hand, on his own clock (the flying part comes from the server and catches up by itself)
	for _, cut in D.Cuts do
		later(cut.t, function()
			local arm = cut.limb == "Left Arm" and left or right
			local dir = K.flat(root.CFrame.LookVector)
			flare = 1
			X.Flash(hand(arm), dir, cut.roll, s, cut.great)
			if not cut.great then
				table.insert(sounds, slashSound(root, 1))
				if own then K.kick(num(0.4, 0.8) * (cut.roll > 0 and 1 or -1)) end
				shake(root.Position, 0.25, 0.1, 40)
				return
			end
			-- the big one: the picture turns to ink, the floor under his front foot breaks
			for _, n in { "great", "boom", "crack" } do table.insert(sounds, layer(D, n, root)) end
			later(cut.t + 0.4, function() layer(D, "rubble", root) end)
			if near then ink({ { "white", 0.05 }, { "black", 0.05 }, { "white", 0.04 } }) end
			local at = K.floor(root.Position + dir * 1.6 * s, rp, 9 * s)
			if at then
				gust(CFrame.new(at + up * 0.25), 2 * s, 13 * s, 0.5, { clear = 0.4 })
				if close then
					for i = 1, 7 do
						local a = i * 0.9 + num(-0.3, 0.3)
						local q, h2 = K.floor(at + V(math.cos(a), 0, math.sin(a)) * num(2.4, 4.4) * s, rp, 9 * s)
						if q then heave(q, h2, V(-math.sin(a), 0, math.cos(a)), 1, 0.6 * s) end
					end
				end
			end
			gust(along(root.Position + dir * 2 * s, dir, up), 2 * s, 12 * s, 0.34, { clear = 0.35 })
			-- the swing it came out of
			local basis = CFrame.lookAt(root.Position, root.Position + dir) * CFrame.Angles(0, 0, math.rad(cut.roll))
			stroke("Shard", root.Position + dir * 5 * s + up * 0.8 * s, basis.RightVector, 30 * s, 1.9 * s, 0.26, INK, { hold = 0.4 })
			shake(root.Position, 3, 0.4, 130)
			if own then
				K.kick(2.4)
				local x = -3 * s
				K.camera(x, 0.8 * s, -1.2, -8, 40)
				task.delay(0.12, function() task.delay(0.55, K.home, 3, K.camera(x, 0.8 * s, -1.2, 0, 12)) end)
			end
		end)
	end

	for i, w in D.Hop do
		tumble(root, legs, s, rp, later, w[1], w[2], 2.2 + 0.5 * i)
		if own then later(w[1], function() K.camera(0, 0.5 * s, -1.6 * s, 4, 6) end) end
	end

	-- lifting the big one: the air around his hands starts to split, then nothing moves
	later(D.Grip, function()
		if own then K.camera(1.5 * s, -0.3 * s, 1.6 * s, -4, 3.5) end
		star(function() return hand(right) end, 3.4 * s, 0.24, WHITE, { near = 1.5 * s })
	end)
	local nextCrack, dark = 0, false
	local loop
	loop = act(D.Length + 0.5, function(_, dt)
		if not alive or not root.Parent then
			loop.dead = true
			return
		end
		local t = T()
		flare = math.max(0, flare - dt / 0.16)
		wide += ((t > D.Grip and 1 or 0) - wide) * (1 - math.exp(-dt * 6))
		if lane[1] then
			if t > last + 0.04 then
				for _, p in lane do p:Destroy() end
				table.clear(lane)
			else
				local dir = K.flat(root.CFrame.LookVector)
				local foot = root.Position - up * (3 * s - 0.08)
				local w = (D.HalfWidth + (D.Great.HalfWidth - D.HalfWidth) * wide) * s
				local on = smooth(t / 0.15)
				local beat = t > D.Grip and 0.35 + 0.35 * math.sin(t * (12 + 26 * math.clamp((t - D.Grip) / (last - D.Grip), 0, 1))) or 0
				for i, way in ways do
					local base = CFrame.lookAt(foot, foot + dir) * CFrame.Angles(0, math.rad(way), 0) * CFrame.new(0, 0, -D.Range / 2)
					local l, r, fill = lane[3 * i - 2], lane[3 * i - 1], lane[3 * i]
					l.CFrame, r.CFrame, fill.CFrame = base * CFrame.new(-w, 0, 0), base * CFrame.new(w, 0, 0), base
					l.Transparency = 1 - on * (0.4 + 0.5 * math.max(flare, beat)) * (i > 1 and 0.6 or 1)
					r.Transparency = l.Transparency
					fill.Size = V(2 * w, 0.03, D.Range)
					fill.Transparency = 1 - on * (0.07 + 0.1 * math.max(flare, beat)) * (i > 1 and 0.5 or 1)
				end
			end
		end
		if close and t > D.Grip + 0.12 and t < last - 0.12 and t > nextCrack then
			local q = (t - D.Grip) / (last - D.Grip)
			nextCrack = t + num(0.05, 0.1) * (1.4 - q)
			local at = (hand(left) + hand(right)) / 2
			stroke("Cut", at + rng:NextUnitVector() * num(0.6, 2.6) * s, num(0, math.pi), num(2.4, 7) * s * (0.5 + q), num(0.08, 0.2) * s, 0.12, rng:NextNumber() < 0.4 and ROSE or INK, { near = num(0, 1.5) * s, hold = 0.5 })
		end
		if t > last + 0.35 and not dark then
			dark = true
			tween(rim, 0.35, { OutlineTransparency = 1 })
		end
		if t > D.Free then -- he may walk out of the laugh
			local v = root.AssemblyLinearVelocity * V(1, 0, 1)
			if own and hum.MoveDirection.Magnitude > 0.1 or not own and v.Magnitude > 5 then
				local a = Rig.For(c)
				if a and a.action and a.action.clip == Clips.Dismantle and not a.action.stopping then a:Stop(0.28) end
				loop.dead = true
			end
		end
	end, function()
		for _, p in lane do p:Destroy() end
		tween(rim, 0.3, { OutlineTransparency = 1 })
		task.delay(0.35, function() rim:Destroy() end)
	end)

	return function(cancelled)
		if not alive then return end
		alive = false
		loop.dead = true
		letGo()
		if own and cancelled then K.home(5) end
		if cancelled then
			quiet()
			for _, sn in sounds do K.hush(sn, 0.15) end
		end
	end
end

-- ------------------------------------------------------------ CLEAVE
-- the rush: he is a streak, the air behind him cut along his path
function X.Dash(c, d)
	local r = rootOf(c)
	if not r then return end
	local s, dir = scaleOf(c), d.dir
	SFX.Play("swing_heavy", d.from, 0.83, 0.81)
	SFX.At(0.055, "swap", d.from, 0.39, 1.2)
	if K.eye(d.from) > 260 then return end
	local rp = K.params()
	local at = K.floor(d.from, rp, 9 * s)
	if at then gust(CFrame.new(at + up * 0.25), 1.5 * s, 8 * s, 0.4, { clear = 0.35 }) end
	gust(along(d.from + dir * 2 * s, dir, up), 1.4 * s, 6 * s, 0.3, { clear = 0.4 })
	spray(d.from - up * 2.6 * s, 5, { dir = (up - dir).Unit, spread = 0.5, speed = 26 * s, life = 0.5, len = 1.2 * s, g = -50 })
	local side, nextAt = dir:Cross(up).Unit, 0
	local goal, late = rootOf(d.victim), d.t0 and math.max(0, clock() - d.t0) or 0
	local skip = Kai.Skip(c)
	table.insert(skip, d.victim)
	act(d.time + 0.05, function(t)
		if not r.Parent then return end
		if goal and goal.Parent and r.Anchored then
			local to = goal.Position - d.from
			local f = K.flat(to)
			local x = math.min(1, (t + late) / d.time)
			local p = d.from + f * math.max(0, (to * V(1, 0, 1)).Magnitude - (d.gap or 2.6 * s)) * x
			p = Kai.Stand(p, s, skip) or p
			r.CFrame = CFrame.lookAt(p, p + f)
		end
		if t < nextAt then return end
		nextAt = t + 0.035
		for sign = -1, 1, 2 do
			stroke("Cut", r.Position + side * sign * num(0.9, 2.3) * s + up * num(-1.8, 1.8) * s - dir * 4 * s, dir, num(8, 15) * s, num(0.14, 0.34) * s, num(0.14, 0.26), rng:NextNumber() < 0.3 and ROSE or INK, { hold = 0.3 })
		end
	end)
	shake(d.from, 0.4, 0.12, 46)
end

local holding = setmetatable({}, { __mode = "k" }) -- [him] = { stop = function }

-- the hand is on its way up: d = { victim, dir, t0 }
function X.Grab(c, d)
	X.Drop(c, true)
	local root, arm, victim = rootOf(c), c:FindFirstChild("Right Arm"), d.victim
	local body = rootOf(victim)
	if not root or not arm or not body then return end
	local s, theirs = scaleOf(c), scaleOf(victim)
	local t0 = d.t0 or clock()
	local function T() return clock() - t0 end
	local own, mine = c == player.Character, victim == player.Character
	local close = K.eye(body.Position) < 140
	local H = { cuts = {}, alive = true }
	holding[c] = H
	-- they claw at his wrist, kick, and give up (their own Blender clip)
	local anim = Rig.For(victim)
	if anim then H.clip = anim:Play(Clips.CleaveHeld, { time = math.max(0, T()) }) end
	local start = body.CFrame
	H.start, H.body, H.victim = start, body, victim
	local throat = Clips.Hold.Throat * theirs
	-- the body hangs from his real fist on this screen; how it swings comes from the Blender file
	local function fist(t)
		local turn = root.CFrame.Rotation * Kai.Held(t)
		return turn + (hand(arm) - turn * throat)
	end
	-- the server has let go of him already, but this hand is still closed (Shared.Ragdoll asks)
	Ragdoll.InHand[victim] = function()
		local t = T()
		if not arm.Parent or t >= C.Toss then return nil end
		return fist(t) * (anim and Ragdoll.Frame(anim.last.root) or CFrame.identity)
	end
	local caught, swung = false, false
	local set, shut
	if close then set, shut = K.wash("KaiMood") end
	local rim = make("Highlight", { Name = "KaiRim", Adornee = c, FillTransparency = 1, OutlineColor = Color3.fromRGB(255, 40, 56), OutlineTransparency = 1, DepthMode = Enum.HighlightDepthMode.Occluded }, K.bin())
	H.sounds = {}
	local beat = false
	H.loop = act(C.Toss + 0.3, function()
		if not root.Parent or not arm.Parent or not body.Parent then
			H.loop.dead = true
			return
		end
		local t = T()
		if body.Anchored then body.CFrame = start:Lerp(fist(t), smooth((t - C.Catch + 0.035) / 0.075)) end
		if not swung and t >= C.Catch - 0.06 then -- the arm comes up from behind his hip: a ring of wind in the plane of the swing
			swung = true
			local from = root.CFrame * V(1.2 * s, 0.3 * s, -0.4 * s)
			gust(along(from, root.CFrame.RightVector, up), 1.5 * s, 3.9 * s, 0.24, { clear = 0.05, spin = 9 })
		end
		if not caught and t >= C.Catch then
			caught = true
			local at = body.CFrame * throat
			star(at, 3 * s, 0.16, WHITE, { near = 1.6 * s })
			spray(at, 9, { dir = up, spread = 0.4, speed = 44 * s, life = 0.42, len = 1.7 * s, g = -60 })
			for i = 1, 4 do -- where the fist went: straight up past the face
				local v = (up + root.CFrame.RightVector * num(-0.3, 0.3)).Unit
				stroke("Shard", at + v * num(2.2, 4) * s, v, num(3, 6) * s, num(0.08, 0.18) * s, 0.16, i == 1 and ROSE or INK, { hold = 0.2 })
			end
			local floor = K.floor(root.Position + d.dir * 1.6 * s, K.params(), 9 * s)
			if floor then gust(CFrame.new(floor + up * 0.25), 1.6 * s, 7.5 * s, 0.42, { clear = 0.4 }) end
			if close then ink({ { "black", 0.045 } }) end
			if set then set(0.35, { Brightness = -0.05, Contrast = 0.2, Saturation = -0.5, TintColor = Color3.fromRGB(255, 214, 216) }) end
			tween(rim, 0.3, { OutlineTransparency = 0.1 })
			shake(at, 1, 0.2, 60)
			if own then
				K.kick(1.4)
				K.camera(-1.6 * s, -0.2 * s, 2.6 * s, -5, 4)
			elseif mine then
				K.camera(0, 0.4 * s, 1.5 * s, -8, 4)
			end
		end
		if not beat and t > 0.36 then
			beat = true
			table.insert(H.sounds, layer(C, "hush", root))
		end
	end, function()
		if shut then shut(0.4) end
		tween(rim, 0.4, { OutlineTransparency = 1 })
		task.delay(0.45, function() rim:Destroy() end)
		if own or mine then K.home(4) end
		for _, l in H.cuts do l.dead = true end
	end)
end

-- one of the eight: a line snaps through them and stays, so they build a cage round the body
local ROLL = { 62, -36, 14, -72, 40, -12, 84, -52 }
function X.Slice(c, d)
	local H, s = holding[c], scaleOf(c)
	local body = rootOf(d.victim)
	local function heart() return body and body.Parent and body.Position or d.pos end
	if K.eye(heart()) > 260 then return end
	local i = d.i
	local roll = math.rad(ROLL[i] or 0)
	local off = V(num(-0.5, 0.5), ((i * 5) % 8 / 7 - 0.5) * 2.6, num(-0.4, 0.4))
	local stay = (C.Cuts - i) * C.CutGap + 0.09
	local line = thread(function() return heart() + off end, roll, num(9, 13) * s, num(0.5, 0.7) * s, stay, 1.4 * s)
	if H then table.insert(H.cuts, line) end
	stroke("Slash", function() return heart() + off * 0.6 end, roll + num(-0.2, 0.2), num(4, 6.5) * s, 0, 0.24, RED, { near = 1.9 * s, delay = 0.02, hold = 0.45 })
	spray(heart() + off * 0.5, 4, { speed = 30 * s, life = 0.4, len = 1.2 * s, g = -30 })
	if i % 2 == 1 then star(heart() + off + V(num(-2, 2), num(-1, 1), 0) * s, num(1.6, 2.6) * s, 0.14, WHITE, { near = 2 * s }) end
	if i == 1 then -- one flick of his free hand starts all of them; he does not move for the rest
		local free = c:FindFirstChild("Left Arm")
		if free then star(hand(free), 2.4 * s, 0.16, WHITE, { near = 0.8 * s }) end
	end
	if i < C.Cuts then return end
	-- the last one: everything that was hanging there falls apart at once
	task.delay(0.09, function()
		local at = heart()
		star(at, 9 * s, 0.24, WHITE, { near = 2.4 * s })
		stroke("Cut", heart, math.rad(-24), 22 * s, 1.5 * s, 0.34, INK, { near = 1.8 * s, hold = 0.4, cool = 0.12 })
		stroke("Cut", heart, math.rad(58), 18 * s, 1.1 * s, 0.32, INK, { near = 1.8 * s, hold = 0.4, cool = 0.12 })
		spray(at, 16, { speed = 48 * s, life = 0.7, len = 2.1 * s, g = -34 })
		gust(facing(at) * CFrame.Angles(math.pi / 2, 0, 0), 1.6 * s, 8 * s, 0.3, { clear = 0.35 })
		if K.eye(at) < 120 then ink({ { "white", 0.045 }, { "black", 0.045 } }) end
		shake(at, 1.3, 0.24, 70)
		table.insert(H and H.sounds or {}, layer(C, "bones", at))
	end)
end

-- and away with it. d = { victim, dir, velocity, t0 } The server lets go a moment early: everything here waits for the hand to open
function X.Toss(c, d)
	local H = holding[c]
	local left = C.Toss - (clock() - (d.t0 or 0))
	if H and left > 0.004 then
		task.delay(left, function() if holding[c] == H and c.Parent then X.Toss(c, d) end end)
		return
	end
	X.Drop(c, true)
	local s = scaleOf(c)
	local root, arm, body = rootOf(c), c:FindFirstChild("Right Arm"), rootOf(d.victim)
	if not root or not arm then return end
	local out = d.velocity and d.velocity.Magnitude > 1 and d.velocity.Unit or root.CFrame.RightVector
	layer(C, "toss", arm)
	if K.eye(root.Position) > 260 then return end
	local at = hand(arm)
	gust(along(at + out * 1.5 * s, out, up), 1.2 * s, 6 * s, 0.32, { clear = 0.4 })
	for i = 1, 4 do stroke("Shard", at + up * num(-1, 1) * s + out * num(2, 5) * s, out, num(6, 12) * s, num(0.14, 0.3) * s, 0.22, i == 1 and ROSE or INK, { delay = 0.015 * i }) end
	if not body then return end
	-- ink trails off the body until it hits the floor, then dust and a thud
	local nextAt, landed, rp = 0, false, K.params()
	rp:AddToFilter(d.victim)
	local lastPos = body.Position
	local loop
	loop = act(2.4, function(t, dt)
		local torso = body.Parent and body.Parent:FindFirstChild("Torso")
		if not torso then
			loop.dead = true
			return
		end
		local p = torso.Position
		local v = (p - lastPos) / math.max(dt, 1 / 240)
		lastPos = p
		if not landed and t > nextAt and v.Magnitude > 14 then
			nextAt = t + 0.035
			stroke(rng:NextNumber() < 0.6 and "Sliver" or "Cut", p + rng:NextUnitVector() * 0.9, v.Unit, num(2.4, 5), num(0.14, 0.32), num(0.2, 0.36), rng:NextNumber() < 0.35 and ROSE or INK, { hold = 0.25 })
		end
		if t > 0.12 and not landed then
			local floor = K.floor(p - up * 2.6, rp, 2)
			if floor and p.Y - floor.Y < 1.5 * scaleOf(d.victim) then
				landed = true
				gust(CFrame.new(floor + up * 0.2), 1.2, 7, 0.45, { clear = 0.35 })
				spray(floor + up * 0.3, 6, { dir = up, spread = 0.7, speed = 24, life = 0.5, len = 1.1, g = -56 })
				layer(C, "fall", body)
				shake(floor, 0.8, 0.16, 50)
				loop.dead = true
			end
		end
	end)
end

-- let go (thrown = the server throws them now; otherwise he was interrupted and they are simply free)
function X.Drop(c, thrown)
	local H = holding[c]
	if not H then return end
	holding[c] = nil
	H.loop.dead = true
	if thrown then return end
	Ragdoll.InHand[H.victim] = nil
	for _, sn in H.sounds do K.hush(sn, 0.1) end
	if H.body.Parent then
		if H.body.Anchored then H.body.CFrame = H.start end
		local a = Rig.For(H.body.Parent)
		if a and H.clip and a.action == H.clip then a:Stop(0.2) end
	end
end

return X
