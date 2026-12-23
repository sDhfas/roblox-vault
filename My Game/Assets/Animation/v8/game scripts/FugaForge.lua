-- ReplicatedStorage/Shared/FugaForge (ModuleScript, CLIENT) - 2026-12-22
-- The wind-up of Flame Arrow (Fuga), third version. User: "slow and mythical, like he is forming up a giant ball of death aimed at his greatest enemy",
-- balanced, no dancing, "the arrow looks better like this in this photo", "make it look a little see through so it's not just like hot lava".
-- It plays SukunaClips.Flame (Blender fuga10.py) and draws the fire that goes with it: same drawings, same style (FireMesh, CastKit) plus three new ones
-- (MoveFX.Fire.Orb / Bolt / Swirl, vault Assets/VFX/Fuga Orb). FugaFX, SukunaFX, SukunaData and SukunaService are not edited: Start() hooks in.
-- TWO LOOKS, KaiData.Flame.Look: "solid" = the drawings as they are (the lava look, the arrow of crossed fans), "clear" = see-through fire with a white-hot
-- heart, the arrow of light and the swirl round his feet. workspace attribute "FugaLook" overrides it while testing. Off completely: KaiData.Flame.New = false.
--   0.4 left fist alight, the ribbon of fire drawn round him   1.0 the right arm goes up, burning, one step in   1.7 that palm comes down on the fire
--   1.7 - 4.0 the ball grows between his palms, everything loose is drawn into it   4.2 - 4.7 he crushes it to a point   5.0 pulled out: the rope
--   5.5 - 6.3 over his head and down into the aim: the rope becomes the arrow   7.2 he lets go                (seconds at Windup 7.2)
-- All frame numbers in here are FIRE frames (the timeline of the wind-up as the user liked it, he lets go on 366). KaiData.Flame.Warp says which frame of the
-- body's animation each of them belongs to: the animation can be drawn out or redone and the fire stays with his hands.
-- The arrow of the see-through look has no drawn edge (user: "it shouldnt be a sharp image of a fire arrow it should be a fire arrow silhouette surrounded
-- by fire"): its shape is only light, fire without outlines (MoveFX.Fire.BoltFire) blows round it. See lance().

local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local Shared = script.Parent
local Fire = require(Shared:WaitForChild("FireMesh"))
local K = require(Shared:WaitForChild("CastKit"))
local Rig = require(Shared:WaitForChild("RigAnimator"))
local Clips = require(Shared:WaitForChild("SukunaClips"))
local Fuga = require(Shared:WaitForChild("FugaFX"))
local Chant = require(Shared:WaitForChild("SukunaChant"))
local DATA = require(Shared:WaitForChild("SukunaData")).Flame
local M = require(Shared:WaitForChild("KaiData")).Flame

local Forge = {}
local up, rng, WHITE = Vector3.yAxis, K.rng, K.WHITE
local key, smooth, along, act, shot, gust, star = K.key, K.smooth, K.along, K.act, K.shot, K.gust, K.star
local CREAM, GOLD, FLAME = Color3.fromRGB(255, 214, 170), Color3.fromRGB(255, 176, 92), Color3.fromRGB(255, 128, 48)
local HOT, WARM = Color3.fromRGB(255, 176, 128), Color3.fromRGB(214, 120, 52) -- (Neon shows brighter than this)
local Maps = require(Shared:WaitForChild("FurnaceMaps"))
local layer, launch = Fuga.Layer, Fuga.Launch -- (the originals, see Start)
local function clearLook() return (Workspace:GetAttribute("FugaLook") or M.Look) == "clear" end

-- everything below is { frame, value, frame, value, .. } of the animation (60 a second, he lets go on 366)
local LEFT = { 6, 0, 15, 0.30, 21, 0.40, 22, 0.60, 25, 0.98, 30, 0.80, 45, 0.74, 64, 0.66, 84, 0.55, 93, 0.6, 97, 0 } -- the fire on his fists
local RIGHT = { 46, 0, 54, 0.42, 66, 0.75, 80, 1, 90, 1, 94, 0.85, 97, 0 }
local RIBBON = { 24.6, 29.2, 33.8, 38.4, 44.5, 50.6, 56.7, 62.8, 69, 75, 81, 86 } -- when each drawing of the sweep belongs
local BALL = { 96, 0.16, 102, 0.22, 108, 0.28, 116, 0.37, 126, 0.48, 138, 0.63, 150, 0.80, 162, 1.00, 174, 1.23, 186, 1.45, 198, 1.67, 208, 1.84, 216, 1.94, 226, 2.00, 232, 1.89, 238, 1.64, 243, 1.26, 248, 0.71, 252, 0.28 } -- its radius in studs: the same numbers his palms follow in Blender (fuga8.py RAD)
local KNOT = { 250, 0.4, 254, 1.3, 262, 1.5, 272, 1.7, 284, 1.5, 300, 1.45, 312, 1, 321, 0.3 } -- how thick the rope is
local PALM = { 264, 0, 268, 0.7, 276, 0.95, 286, 0.7, 296, 0 } -- fire standing off the upper hand while he pulls it
local DRAG = { 48, 0, 56, 1, 90, 1, 97, 0.6, 100, 0, 254, 0, 262, 0.9, 272, 0.5, 290, 0.4, 320, 0 } -- flames his hands drag behind them
local HEAD = { 292, 0.06, 302, 0.30, 314, 0.60, 321, 0.80, 322.5, 1.32, 328, 0.98, 346, 1.08, 366, 1.36 } -- the arrow grows out of the front end of the rope
local LANCE = { 290, 0.05, 300, 0.30, 312, 0.62, 321, 0.80, 322.5, 1.12, 328, 0.92, 346, 0.98, 366, 1.12 } -- the same for the arrow of light
local PLUME = { 306, 0.2, 322, 0.4, 330, 1, 366, 1.25 }
local GLOW = { 6, 0, 21, 0.4, 22.5, 2.6, 34, 1.2, 90, 0.9, 97, 1.7, 104, 0.5, 150, 0.8, 216, 1.5, 226, 1.6, 246, 1.2, 252, 2.8, 258, 0.9, 300, 0.8, 322, 2.2, 332, 1.3, 366, 1.8 } -- (low: he stands right next to it, more bleaches his arms out)
local FLARE = { 290, 0.45, 308, 0.72, 321, 0.85, 323, 1.3, 332, 0.94, 366, 1.1 } -- how much fire is round the arrow of light
local RING = { 256, 0, 288, 0.5, 321, 0.65, 324, 1, 334, 0.8, 366, 1 } -- the low ring of fire round him
local SWIRL = { 98, 0, 120, 0.35, 160, 0.7, 216, 1, 244, 0.6, 252, 0.3, 262, 0.55, 322, 1, 366, 1.1 }
local FIRES = { { -4.1, 0.9, 0.52 }, { 3.9, 1.7, 0.56 }, { -2.2, 4.2, 0.44 }, { 2.3, -4, 0.5 }, { 5, -1.4, 0.38 }, { -4.9, -2.1, 0.42 } } -- (far enough out that his feet stay in sight)
-- the drawings of the explosion, cloned ahead of time: a part that has only just been made can miss its first frame
local BLAST = { Beam = 1, Lines = 1, Foot = 1, Skirt = 1, BurstB = 1, Rays = 1, Shard = 11, Star = 1, Wind = 1 }

local function hand(arm) return arm.CFrame * Vector3.new(0, -arm.Size.Y / 2, 0) end
local function short(v, most) return v.Magnitude > most and v.Unit * most or v end

-- a patch of burning ground. The returned act has .out: set it to os.clock() to put it out early
local function burn(at, size, life, delay)
	local h = Fire.New("Ground")
	local off, rate = rng:NextInteger(0, 7), rng:NextNumber(10, 13)
	local cf = CFrame.new(at - up * 0.06 * size) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0)
	local a
	a = act(life + delay, function(t)
		t -= delay
		if t < 0 then return end
		local g = smooth(t / 0.3) * (1 + 0.2 * math.exp(-t * 9)) * math.clamp((life - t) / 0.45, 0, 1) ^ 0.8
		if a.out then
			g *= 1 - smooth((os.clock() - a.out) / 0.22)
			if g < 0.03 then a.dead = true return end
		end
		h:Show(1 + off + t * rate, cf, Vector3.new(size * (0.55 + 0.45 * g), size * math.max(g, 0.02), size * (0.55 + 0.45 * g)))
	end, function() h:Destroy() end)
	return a
end

-- something round and hot: the heart of the fire (only in the see-through look). See-through parts are drawn in the order of their distance, so it sits a
-- little towards the viewer: otherwise it would pop in and out as the flames turn
local function heart(color, trans)
	local p = K.part(Vector3.one * 0.05, CFrame.new(0, -500, 0), color, 1)
	p.Name = "FugaHeart"
	p.Shape = Enum.PartType.Ball
	return { p = p, show = function(at, d, near, more)
		if d < 0.06 then p.Transparency = 1 return end
		p.Transparency = math.min(1, trans + (more or 0))
		p.Size = Vector3.one * d
		p.CFrame = CFrame.new(at + (Workspace.CurrentCamera.CFrame.Position - at).Unit * near)
	end }
end

-- the arrow of light: soft strokes (a round glow pulled long, always turned to the viewer) = shaft, point and four barbs, each white-hot inside a
-- yellow one inside an orange one, in a red haze; the barbs cool down to orange towards their ends, or they look like white feathers. The whole arrow burns
-- inside three bodies of fire: a wide one that starts in front of the point and wraps the head, one between, one along the shaft.
-- cf = its point, looking the way it flies; h = its size
local function cool(a, b, c) return ColorSequence.new({ ColorSequenceKeypoint.new(0, a), ColorSequenceKeypoint.new(0.45, b), ColorSequenceKeypoint.new(1, c) }) end
local function lance()
	local host = K.part(Vector3.one * 0.05, CFrame.new(0, -500, 0), WHITE, 1)
	host.Name = "FugaLance"
	local nodes, beams = {}, {}
	local function stroke(a, b, ta, tb, w, layers)
		local A, B = K.make("Attachment", {}, host), K.make("Attachment", {}, host)
		local turn = CFrame.Angles(0, math.pi / 2, 0)
		table.insert(nodes, { A, a, CFrame.lookAt(Vector3.zero, ta) * turn, B, b, CFrame.lookAt(Vector3.zero, tb) * turn })
		for _, q in layers do
			local x = K.make("Beam", { Attachment0 = A, Attachment1 = B, Segments = 12, FaceCamera = true, TextureMode = Enum.TextureMode.Stretch, TextureLength = 1, TextureSpeed = 0,
				LightEmission = 1, LightInfluence = 0, Color = typeof(q[2]) == "Color3" and ColorSequence.new(q[2]) or q[2], Transparency = NumberSequence.new(0), ZOffset = 0, Width0 = 0, Width1 = 0 }, host)
			Maps.apply(x, "Ember")
			table.insert(beams, { x, w * q[1], q[3], (b - a).Magnitude / 3, q[4] })
		end
	end
	local V, back, C = Vector3.new, Vector3.zAxis, Color3.fromRGB
	-- { width, colour, brightness, how far it is pulled towards the viewer }: the light shines through the fire, also for him, who looks at it from behind
	local HOT_ = { { 2.1, C(255, 112, 34), 0.8, 1.3 }, { 0.9, C(255, 190, 86), 1.6, 1.5 }, { 0.5, C(255, 248, 232), 3.4, 1.7 } }
	local BARB = { { 2.1, cool(C(255, 120, 34), C(255, 84, 20), C(255, 40, 8)), 0.8, 1.3 }, { 0.95, cool(C(255, 200, 70), C(255, 150, 34), C(255, 84, 14)), 1.5, 1.5 }, { 0.42, cool(C(255, 244, 200), C(255, 214, 90), C(255, 150, 40)), 2.6, 1.7 } }
	stroke(V(0, 0, -0.7), V(0, 0, 5.6), back, back, 0.45, HOT_)
	stroke(V(0, 0, -1), V(0, 0, 1.3), back, back, 0.65, HOT_)
	for _, d in { up, -up, Vector3.xAxis, -Vector3.xAxis } do
		local k = d.X == 0 and 1 or 0.72
		stroke(d * -0.16 * k - back * 0.6, d * 2.15 * k + back * 2.2 * k, d + back * 0.62, d + back * 1.1, 0.45 * k, BARB)
	end
	stroke(V(0, 0, -2.2), V(0, 0.5, 7.5), back, back, 3.4, { { 1, C(255, 84, 20), 0.42, -1 } })
	stroke(V(0, 0, -1.6), V(0, 0.2, 3.6), back, back, 3.9, { { 1, C(255, 110, 30), 0.36, -1 } })
	-- { drawings a second, first drawing, how far in front of the point it starts, turned, size, colour }: the outer one is the reddest, the arrow stands out in it
	local BODY = { { 14, 1, 0.85, 0, V(1.62, 1.62, 1), C(255, 204, 168) }, { 12, 5, 0.45, 0.8, V(1.3, 1.3, 0.95), C(255, 218, 178) }, { 13, 3, -0.1, 1.7, V(0.95, 0.95, 1.15), C(255, 238, 200) } }
	local bodies = {}
	for i, q in BODY do bodies[i] = Fire.New("BoltFire", q[6]) end
	return { show = function(cf, h, flames, power, t)
		host.CFrame = cf
		for _, n in nodes do
			n[1].CFrame, n[4].CFrame = n[3] + n[2] * h, n[6] + n[5] * h
		end
		local beat = math.floor(t * 15) -- (it flickers on twos, like the drawings)
		for i, q in beams do
			local w = q[2] * h * (1 + 0.13 * math.sin(beat * 2.3 + i * 1.7))
			q[1].Width0, q[1].Width1, q[1].CurveSize0, q[1].CurveSize1, q[1].Brightness = w, w, q[4] * h, q[4] * h, q[3] * power
			q[1].ZOffset = q[5] * h
		end
		for i, q in BODY do bodies[i]:Show(q[2] + t * q[1], cf * CFrame.new(0, 0, -q[3] * h * flames) * CFrame.Angles(0, 0, q[4]), q[5] * h * flames) end
	end, destroy = function()
		for _, b in bodies do b:Destroy() end
		host:Destroy()
	end }
end

-- ctx = { root, left, right, s, windup, own, near, quality, clock }   clock() = seconds since the cast, server time (SukunaFX.flameDraw)
-- returns stop(released)
local function draw(ctx)
	local root, left, right, s, W = ctx.root, ctx.left, ctx.right, ctx.s, ctx.windup
	local rate = M.Last / 60 / W -- seconds of animation per second
	local pace = M.Shot / 60 / W -- and of fire, on average
	local see = clearLook()
	local c = root.Parent
	if Players.LocalPlayer:GetAttribute("Graphics") == "LOW" then ctx.quality = false end -- (PerformanceController: fewer sparks and stones)
	local torso = c:FindFirstChild("Torso") or root
	local hum, anim = c:FindFirstChildOfClass("Humanoid"), Rig.For(c)
	local mine = anim and anim:Play(Clips.Flame, { time = math.min(ctx.clock() * rate, Clips.Flame.length - 0.05), speed = rate }) -- (over the old clip SukunaFX has just started)

	Fire.Warm({ Hand = 2, Burst = 1, Whip = 1, Orb = 1, Braid = 1, Stream = 2, Arrow = see and 0 or 2, BoltFire = see and 3 or 0, Swirl = see and 1 or 0, Skirt = see and 1 or 0, Ground = 2, Wind = 1, Star = 1, Rays = 1, Shard = 8 })
	task.delay(math.max(0.7, W - 1.6), Fire.Warm, BLAST)
	local fistL, fistR, palm, ribbon, rope, orb = Fire.New("Hand"), Fire.New("Hand"), Fire.New("Hand"), Fire.New("Whip"), Fire.New("Braid"), Fire.New("Orb")
	local dragL, dragR, stream = Fire.New("Stream"), Fire.New("Stream"), Fire.New("Stream")
	local headA, headB, light_, swirl, ring
	local hearts = {}
	if see then
		light_, swirl, ring = lance(), Fire.New("Swirl"), Fire.New("Skirt")
		for i, q in { { HOT, 0.16 }, { WARM, 0.55 }, { HOT, 0.24 }, { HOT, 0.24 } } do hearts[i] = heart(q[1], q[2]) end -- ball, its glow, the two fists
	else
		headA, headB = Fire.New("Arrow"), Fire.New("Arrow")
	end
	local lamp = K.part(Vector3.one * 0.05, root.CFrame, WHITE, 1)
	lamp.Name = "FugaLight"
	local light = K.make("PointLight", { Color = FLAME, Range = 15 * s, Brightness = 0, Shadows = false }, lamp)
	local lastL, lastR, velL, velR, debt, tip, core = hand(left), hand(right), Vector3.zero, Vector3.zero, 0, nil, nil
	local fires = {}
	local set, close
	if ctx.near then
		set, close = K.wash("FugaMood")
		set(0.9, { Brightness = -0.08, Contrast = 0.12, Saturation = 0.05, TintColor = Color3.fromRGB(255, 216, 192) })
	end
	local dim = ctx.near and K.glow(1, 0.3) or nil
	if ctx.own then K.camera(2 * s, 0.35 * s, 1, -2, 3) end
	-- "Fuga", in the same caption as the World Cutting Slash chant (the old one above his head is switched off in Start)
	local words = ctx.near and Chant.Begin({ { At = DATA.FugaAt, Text = DATA.Bubble.Text, Kanji = DATA.Bubble.Kanji } }, W + 1, ctx.clock(), c:FindFirstChild("Head") or root, s) or nil
	if words then words.gui.StudsOffset = Vector3.new(1.1, 1.75, 1.6) * s end -- (a little higher than the chant: the arrow is where that one sits)

	local function base(flat) -- the floor under him, facing the way he looks. flat = under his body (he steps forward), otherwise under his root
		local ground, look = root.Position - up * 3 * s, K.flat(root.CFrame.LookVector)
		if flat then ground = Vector3.new(torso.Position.X, ground.Y, torso.Position.Z) end
		return CFrame.lookAt(ground, ground + look)
	end
	local function ball(f) -- its middle and its radius
		local r = key(f, BALL)
		local high = -0.12 + 0.26 * smooth((f - 110) / 106) - 0.14 * smooth((f - M.Crush) / 24)
		return torso.CFrame * Vector3.new(0, high * s, -(0.78 + r) * s), r * s
	end
	-- everything loose is drawn into it: thin strokes that spiral in from all round
	local strokes = {}
	for i = 1, ctx.quality and 14 or 6 do strokes[i] = { h = Fire.New("Shard", i % 3 == 0 and CREAM or i % 3 == 1 and GOLD or FLAME), t = 0, idle = true } end
	-- and small stones lift off the floor, hang there, and fall when he crushes it
	local stones = {}
	local function lift()
		local rp = K.params()
		for i = 1, ctx.quality and 11 or 0 do
			local a = i * 2.4 + rng:NextNumber(-0.3, 0.3)
			local at, hit = K.floor(root.Position + Vector3.new(math.cos(a), 0, math.sin(a)) * rng:NextNumber(3, 7.5) * s, rp, 6 * s)
			if at then
				local z = rng:NextNumber(0.16, 0.5) * s
				local col = (hit.Instance:IsA("BasePart") and hit.Instance.Color or Color3.fromRGB(90, 80, 80)):Lerp(Color3.fromRGB(24, 18, 20), 0.45)
				table.insert(stones, { p = K.part(Vector3.new(z, z * 0.7, z * 0.85), CFrame.new(at - up * z), col, 0, Enum.Material.Slate), at = at, high = rng:NextNumber(0.6, 3.4) * s, wait = rng:NextNumber(0, 0.9), spin = rng:NextUnitVector() * rng:NextNumber(0.3, 1), born = os.clock(), z = z })
			end
		end
	end

	-- what happens once, on its frame: at(frame, function(late)). Somebody who joins in the middle does not get what is long over
	local beats = {}
	local function at(f, fn) table.insert(beats, { f, fn }) end
	at(M.Ignite, function()
		local p0 = hand(left)
		shot("Burst", 3.2 * s, 22, function() return CFrame.new(p0:Lerp(lastL, 0.5)) end)
		gust(base() * CFrame.new(0, 0.15 * s, 0), 1.6 * s, 6 * s, 0.45, { clear = 0.3 })
		K.embers(p0, ctx.quality and 16 or 7, { speed = 18 * s, life = 0.85, size = 0.3 * s, g = -14, from = 0.6 * s })
	end)
	at(60, function(late) layer("sweep", right, late, 0.8) end) -- the other arm going up and over
	at(M.Clap, function(late) -- the palm comes down on the fire
		K.layer(M.Clap_, "Fuga_clap", root, late)
		local p = hand(left):Lerp(hand(right), 0.5)
		shot("Rays", 3.6 * s, 20, CFrame.new(p) * CFrame.Angles(0, rng:NextNumber(0, 6), 0))
		gust(base(true) * CFrame.new(0, 0.15 * s, 0), 1.8 * s, 8 * s, 0.55, { spin = 1.2, clear = 0.3 })
		K.embers(p, ctx.quality and 12 or 6, { speed = 14 * s, life = 0.7, size = 0.24 * s, g = -10, from = 0.4 * s })
		if set then set(1.8, { Brightness = -0.13, Contrast = 0.17, Saturation = 0.02, TintColor = Color3.fromRGB(255, 206, 180) }) end
		if ctx.own then K.camera(3.6 * s, 0.7 * s, 0.4, 0, 1.6) end
	end)
	at(M.Clap + 8, function(late) K.layer(M.Grow_, "Fuga_grow", root, late) lift() end)
	for i, f in M.Beat do -- it beats like a heart, and every beat pulls the air in
		at(f, function(late)
			K.layer(M.Beat_, "Fuga_beat", root, late, 0.7 + 0.15 * i)
			gust(base(true) * CFrame.new(0, 0.15 * s, 0), (6.5 + i) * s, 1.8 * s, 0.75, { spin = 2.4, clear = 0.35 })
		end)
	end
	at(200, function() -- the heat sets the floor alight
		local rp = K.params()
		for i, q in FIRES do
			if i > 3 and not ctx.quality then break end
			local p = K.floor(base(true) * Vector3.new(q[1] * s, 0, q[2] * s), rp, 5 * s)
			if p then table.insert(fires, burn(p, q[3] * s, W - ctx.clock() + 0.4, 0.12 * i)) end
		end
	end)
	at(M.Crush, function(late) K.layer(M.Press_, "Fuga_press", root, late) end)
	at(M.Snap, function(late) -- all of it in one point
		K.layer(M.Snap_, "Fuga_snap", root, late)
		local p = core or hand(left)
		star(p, 4.2 * s, 0.32, CREAM, { near = 0.6 * s, fall = 0.7 })
		shot("Rays", 5 * s, 18, CFrame.new(p) * CFrame.Angles(rng:NextNumber(0, 6), rng:NextNumber(0, 6), 0))
		gust(base(true) * CFrame.new(0, 0.15 * s, 0), 1.5 * s, 9 * s, 0.6, { spin = -1.4, clear = 0.25 })
		K.embers(p, ctx.quality and 16 or 7, { speed = 17 * s, life = 0.75, size = 0.25 * s, g = -10, from = 0.3 * s })
		for _, q in stones do q.fall = os.clock() end
		if ctx.own then
			K.camera(3.1 * s, 0.45 * s, 1.6, -4, 5)
			K.kick(-0.7)
		end
	end)
	at(M.Rope, function(late) layer("rope", right, late) end)
	-- the arrow snaps into shape, wind snaps round him
	at(M.Nock, function()
		local look = K.flat(root.CFrame.LookVector)
		local side = look:Cross(up)
		shot("Burst", 1.1 * s, 24, function() return along((tip or lastL) - look * 0.6 * s, up * 0.75 + look * 0.65, side) end)
		gust(base(true) * CFrame.new(0, 0.15 * s, 0), 2 * s, 7 * s, 0.55, { spin = -1.6, clear = 0.3 })
		K.embers(lastL, ctx.quality and 12 or 5, { speed = 15 * s, life = 0.7, size = 0.26 * s, g = -8, from = 0.5 * s })
		if ctx.own then K.camera(3.2 * s, 0.3 * s, 2.2, -7, 4) end
	end)
	at(M.Glint, function()
		if ctx.near then star(function() return tip or lastL end, 1.7 * s, 0.24, CREAM, { near = 0.3 }) end
	end)
	table.sort(beats, function(a, b) return a[1] < b[1] end)

	local dying, loop
	loop = act(W + 1, function(_, dt)
		if not root.Parent or not left.Parent or not right.Parent then loop.dead = true return end
		local t = ctx.clock()
		local f = key(t * 60 * rate, M.Warp)
		local life = 1
		if dying then
			life = 1 - smooth((os.clock() - dying) / 0.16)
			if life < 0.03 then loop.dead = true return end
		end
		local look = K.flat(root.CFrame.LookVector)
		local side = look:Cross(up)
		local L, R = hand(left), hand(right)
		if dt > 0 then
			local k = 1 - math.exp(-dt * 24)
			velL, velR = velL:Lerp((L - lastL) / dt / s, k), velR:Lerp((R - lastR) / dt / s, k)
		end
		lastL, lastR = L, R
		while beats[1] and f >= beats[1][1] and not dying do
			local b = table.remove(beats, 1)
			local late = (f - b[1]) / 60 / pace
			if late < 0.35 then b[2](late) end
		end

		-- the fire on his fists streams away from where the hands are going
		for i, q in { { fistL, L, velL, LEFT, 0 }, { fistR, R, velR, RIGHT, 3 } } do
			local k = key(f, q[4]) * s * life
			if k > 0.04 * s then
				local y = up - short(q[3], 45) * 0.045
				if y.Magnitude < 0.2 then y = up end
				q[1]:Show(1 + q[5] + t * 13, along(q[2] - y.Unit * 0.45 * k, y, side), k)
			else
				q[1]:Hide()
			end
			if see then hearts[2 + i].show(q[2] - up * 0.05 * k, 0.55 * k, 0.4 * k) end
		end

		-- the sweep: a ribbon of fire off the left hand, round behind him and back in
		if f >= 23 and f < 92 then
			local n = 1
			for i, q in RIBBON do if q <= f + 1.6 then n = i end end
			ribbon:Show(n, base(true), s * life * math.clamp((92 - f) / 6, 0.05, 1))
		else
			ribbon:Hide()
		end

		-- the ball
		local d0, r0
		if f >= M.Clap - 1 and f < M.Snap + 5 then
			d0, r0 = ball(f)
			core = d0
			local beat = 0
			for _, b in M.Beat do if f > b then beat = math.max(beat, math.exp(-(f - b) / 9)) end end
			local tight = smooth((f - M.Crush) / (M.Snap - M.Crush)) -- it fights him while he crushes it
			local r = r0 * (1 + 0.09 * beat + 0.02 * math.sin(t * 23) + 0.05 * tight * math.sin(t * 61)) * life
			orb:Show(1 + t * (11 + 9 * tight), CFrame.new(d0) * CFrame.Angles(0.25, t * (1.1 + 5 * tight), 0.18), r * 0.98)
			if see then
				hearts[1].show(d0, r * (0.78 + 0.5 * tight), 0.5 * r)
				hearts[2].show(d0, r * (1.24 + 0.3 * tight), 0.45 * r, -0.1 * beat)
			end
		else
			orb:Hide()
			if see then hearts[1].show(L, 0, 0) hearts[2].show(L, 0, 0) end
		end
		-- drawn in: denser and faster the bigger it is, gone when it is crushed
		local want = f > M.Clap + 10 and f < M.Crush + 14 or f > 292 and f < M.Nock
		for i, q in strokes do
			q.t += dt
			if q.t >= (q.long or 0) then
				q.at = nil
				if want and not dying and d0 or want and tip then
					q.t, q.long, q.at = q.idle and -rng:NextNumber(0, 0.7) or 0, rng:NextNumber(0.5, 0.8), rng:NextUnitVector() * rng:NextNumber(4.2, 7) * s
					q.idle = false
					q.turn, q.axis = rng:NextNumber(1.4, 2.6), (up + rng:NextUnitVector() * 0.5).Unit
				else
					q.idle = true
				end
			end
			if q.at and q.t >= 0 then
				local x = q.t / q.long
				local to = d0 or tip or L
				local function place(u) return to + CFrame.fromAxisAngle(q.axis, q.turn * u) * (q.at * ((1 - u) ^ 1.6 + 0.02)) end
				local p, p2 = place(x), place(math.min(1, x + 0.05))
				local v = p2 - p
				if v.Magnitude > 1e-3 and p.Y > root.Position.Y - 2.9 * s then
					local long = (0.4 + 1.5 * x) * s * math.sin(math.pi * math.clamp(x * 1.05, 0, 1)) * life
					local eye = Workspace.CurrentCamera.CFrame.Position - p
					local z = eye - v.Unit * eye:Dot(v.Unit)
					if long > 0.05 and z.Magnitude > 0.05 then
						z = z.Unit
						q.h:Show(1 + i, CFrame.fromMatrix(p, v.Unit, z:Cross(v.Unit), z), Vector3.new(long / 2, 0.05 * s / 0.15, 1))
					else
						q.h:Hide()
					end
				else
					q.h:Hide()
				end
			else
				q.h:Hide()
			end
		end
		for i = #stones, 1, -1 do
			local q = stones[i]
			local x = os.clock() - q.born - q.wait
			local y = q.high * smooth(x / 1.9) + 0.12 * s * math.sin(x * 1.7 + i) * smooth(x)
			if q.fall or dying then
				local z = os.clock() - (q.fall or dying)
				y -= 0.5 * 60 * z * z
				if y < -q.z then
					q.p:Destroy()
					table.remove(stones, i)
					continue
				end
			end
			q.p.CFrame = CFrame.new(q.at + up * y) * CFrame.Angles(q.spin.X * x, q.spin.Y * x, q.spin.Z * x)
		end

		-- the rope he pulls out of it: it is the shaft in the end
		local gap = R - L
		local d = math.max(gap.Magnitude, 0.05)
		if f >= M.Snap - 1 and f < 321 then
			local w = key(f, KNOT) * s * life
			rope:Show(1 + t * 14, along(L - gap / d * 0.12 * s, gap, look), Vector3.new(w, (d + 0.15 * s) / 2.6, w))
			local q = key(f, PALM) * s * life
			if q > 0.04 * s then palm:Show(5 + t * 13, along(R - up * 0.3 * q, up + gap / d * 0.5, side), q) else palm:Hide() end
		else
			rope:Hide()
			palm:Hide()
		end
		-- flames dragged behind the moving hands
		local g = key(f, DRAG) * life
		for i, q in { { dragL, L, velL }, { dragR, R, velR } } do
			local v = short(q[3], 22)
			local long = v.Magnitude * 0.16 * g * s
			if long > 0.5 * s and (i == 2 or f > 88) then
				q[1]:Show(1 + 3 * i + t * 14, CFrame.lookAt(q[2], q[2] + v), Vector3.new(0.2 * s, 0.2 * s, long / 11))
			else
				q[1]:Hide()
			end
		end

		local pull = math.clamp((f - M.Nock) / (M.Shot - M.Nock), 0, 1)
		local shiver = (side * math.sin(t * 43) + up * math.sin(t * 57 + 1)) * 0.03 * s * pull * pull
		if see and f >= 290 then
			-- the arrow of light: it lies against the front of his bow hand and runs back past the other one
			local h = key(f, LANCE) * s * (1 + 0.025 * math.sin(t * 40)) * life
			local o = L + side * 0.5 * s * smooth((f - 292) / 26) + up * 0.12 * s + look * (0.35 * s + 1.15 * h) + shiver
			local to = (look + (L - R).Unit * 0.0001):Lerp((L - R).Unit, 1 - smooth((f - 296) / 24)).Unit -- (grows along the rope, then lines up with the shot)
			light_.show(CFrame.lookAt(o, o + to), h, key(f, FLARE), 0.35 + 0.65 * smooth((f - 292) / 26), t)
			tip = o + to * 0.2 * h
		elseif not see and f >= 292 then
			-- the arrow of fire: two fans crossed like an X, so its barbs clear his body from behind too; it grows and shivers as he draws
			local h = key(f, HEAD) * s * (1 + 0.03 * math.sin(t * 40)) * life
			local o = L + look * 1.55 * h + up * 0.05 * s + shiver
			local aim = CFrame.lookAt(o, o + look)
			headA:Show(1 + t * 13, aim * CFrame.Angles(0, 0, 0.72), h)
			headB:Show(4 + t * 13, aim * CFrame.new(0, 0, 0.12 * s) * CFrame.Angles(0, 0, 0.72 + math.pi / 2), h * 0.94)
			tip = o + look * 0.4 * h
		end
		if f >= 306 and not see then
			local y = -gap / d
			local nose = L + y * 0.2 * s
			local w = 0.3 * s * life * smooth((f - 304) / 14)
			stream:Show(1 + t * 14, CFrame.lookAt(nose, nose + y), Vector3.new(w, w, (d + 3.6 * key(f, PLUME) * s) / 11))
		end
		if see then
			local w = key(f, SWIRL) * life
			if w > 0.03 then
				local cf = base(true) * CFrame.new(0, 0.1 * s, 0) * CFrame.Angles(0, -t * 1.6, 0)
				swirl:Show(1 + t * 9, cf, Vector3.new(3.4 * w * s, 1.6 * s, 3.4 * w * s))
			else
				swirl:Hide()
			end
			local g = key(f, RING) * life
			if g > 0.03 then ring:Show(1 + t * 12, base(true), Vector3.new(3.8 * s, 1.25 * g * s, 3.8 * s)) else ring:Hide() end
		end

		lamp.Position = (f >= 292 and tip and tip - look * 2 * s or d0 or f > M.Clap and L + gap * 0.5 or L) + (look * 1.4 + up * 1.2) * s
		light.Brightness = key(f, GLOW) * (0.9 + 0.1 * math.sin(t * 31) + 0.05 * math.sin(t * 53)) * life
		light.Range = (15 + (r0 or 0) / s * 5) * s
		debt += dt * (f < M.Ignite and 5 or f < M.Clap and 13 or f < M.Crush and 6 or 12 + 20 * pull) * (ctx.quality and 1 or 0.5) * life
		if debt >= 1 then
			debt -= 1
			K.embers(f < M.Clap and L or d0 or f < 300 and L + gap * rng:NextNumber() or L - look * rng:NextNumber(0, 2) * s, 1, { speed = 3 * s, life = 0.9, size = 0.15 * s, g = 9, drag = 1.4, from = r0 or 0.4 * s })
		end
	end, function()
		for _, h in { fistL, fistR, palm, ribbon, rope, orb, dragL, dragR, stream } do h:Destroy() end
		for _, h in { headA or false, headB or false, swirl or false, ring or false } do if h then h:Destroy() end end
		if light_ then light_.destroy() end
		for _, q in strokes do q.h:Destroy() end
		for _, q in hearts do q.p:Destroy() end
		for _, q in stones do q.p:Destroy() end
		K.tween(light, 0.15, { Brightness = 0 })
		task.delay(0.2, function() lamp:Destroy() end)
	end)

	return function(released)
		if words then
			if released then -- the caption stays a moment, then fades like the ones of the chant
				task.delay(0.35, function()
					if words.dead or not words.gui.Parent then return end
					for _, o in words.gui:GetDescendants() do
						if o:IsA("TextLabel") then K.tween(o, 0.3, { TextTransparency = 1 }) elseif o:IsA("Frame") then K.tween(o, 0.3, { BackgroundTransparency = 1 }) end
					end
					task.delay(0.32, function() words:Destroy() end)
				end)
			else
				words:Destroy()
			end
		end
		if released then
			loop.dead = true
			if see and root.Parent then -- what lies on the floor goes out a moment after the arrow has left
				local cf, a, b = base(true), Fire.New("Swirl"), Fire.New("Skirt")
				act(0.5, function(x)
					local g = 1 - smooth(x / 0.5)
					a:Show(1 + x * 9, cf * CFrame.new(0, 0.1 * s, 0) * CFrame.Angles(0, -x * 1.6, 0), Vector3.new((3.7 + 2 * x) * s, 1.6 * s * g + 0.02, (3.7 + 2 * x) * s))
					a:Clear(1 - g)
					b:Show(1 + x * 12, cf, Vector3.new((3.8 + x) * s, 1.25 * g * s + 0.02, (3.8 + x) * s))
				end, function() a:Destroy() b:Destroy() end)
			end
			if close then close(0.5) end
			if dim then dim(1.4) end
			-- once the server lets him walk again (0.3 s) he may walk on out of the pose
			local after
			after = act(1.6, function(x)
				if not anim or anim.action ~= mine or not root.Parent then after.dead = true return end
				local moving = ctx.own and hum and hum.MoveDirection.Magnitude > 0.1 or not ctx.own and (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude > 5
				if x > 0.32 and moving then
					anim:Stop(0.3)
					after.dead = true
				end
			end)
			if ctx.own then -- a kick, then it stays over the shoulder so he can watch the arrow go in (FugaFX.Bloom lets it go)
				K.camera(3.2 * s, 0.3 * s, -1.2, 7, 20)
				K.kick(-1.5)
				task.delay(0.14, function()
					local mark = K.camera(3.2 * s, 0.3 * s, -0.4, 0, 3.5)
					task.delay(3, K.home, 3, mark)
				end)
			end
		else
			dying = os.clock()
			for _, a in fires do a.out = dying end
			if close then close(0.25) end
			if dim then dim(0.3) end
			if ctx.own then K.home(6) end
			if anim and anim.action == mine then anim:Stop(0.14) end
		end
	end
end

-- which drawings are fire, and how much of KaiData.Flame.Clear each of them gets (ink, light and stone stay solid). Only Fuga uses these sets
local FLAMES = { Hand = 1, Whip = 1, Braid = 1, Stream = 1, Arrow = 1, Orb = 1.08, Burst = 1.1, BurstB = 1.1, Ground = 1, Foot = 0.7, Skirt = 1.1, BoltFire = 1.3, Swirl = 0.7 }

function Forge.Start()
	if not M.New then return end
	require(Shared:WaitForChild("KaiData")).FlameTimes(DATA)
	K.preload({ M.Clap_, M.Press_, M.Grow_, M.Beat_, M.Snap_ })
	Fuga.Draw = draw
	-- SukunaFX plays the rope sound at a fixed 0.89 s, where the old animation pulled it: ours comes from draw()
	Fuga.Layer = function(name, ...)
		if name == "rope" then return nil end
		return layer(name, ...)
	end
	-- the see-through look: every fire handle that is made from now on starts out thinner, and fades from there
	local make, swap = Fire.New, false
	Fire.New = function(name, color)
		local h = make(name, color)
		if swap and name == "Arrow" then h.Show = function() end end -- (the drawn arrow in flight stays away, lance() flies instead)
		local k = FLAMES[name]
		if k and clearLook() then
			local thin = math.clamp(M.Clear * k, 0, 0.9)
			local clear = h.Clear
			h.clear = thin
			h.Clear = function(self, a) clear(self, 1 - (1 - a) * (1 - thin)) end
		end
		return h
	end
	-- and the arrow in flight is the arrow of light as well
	Fuga.Launch = function(...)
		swap = clearLook()
		local q = table.pack(pcall(launch, ...))
		swap = false
		if not q[1] then error(q[2], 0) end
		if clearLook() then
			local d, lamp = ..., q[3]
			local s, dir, gone = d.scale or 1, d.dir, false
			local side = dir:Cross(up).Unit
			local arrow, born = lance(), Workspace:GetServerTimeNow()
			act(d.range / d.speed + 0.5, function() -- (the same path as FugaFX.Launch, worked out from the server's clock)
				if gone or not lamp.Parent then return end
				local t = math.max(0, Workspace:GetServerTimeNow() - (d.sentAt or born))
				local at = d.origin + dir * math.min(d.range, t * d.speed + 2.2 * s) + (up * 0.7 + side * 0.35) * s * (1 - smooth(t / 0.22))
				arrow.show(CFrame.lookAt(at, at + dir), s * (1.04 + 0.18 * smooth(t / 0.15)), 1.15, 1, t)
			end, function() arrow.destroy() end)
			local stop = q[2]
			q[2] = function(...)
				if not gone then gone = true arrow.destroy() end
				return stop(...)
			end
		end
		return table.unpack(q, 2, q.n)
	end
	-- the caption above his head: we show it beside his head, like the World Cutting Slash chant
	local gui = Players.LocalPlayer:WaitForChild("PlayerGui")
	gui.ChildAdded:Connect(function(o) if o.Name == "FugaSubtitle" then o.Enabled = false end end)
end

return Forge
