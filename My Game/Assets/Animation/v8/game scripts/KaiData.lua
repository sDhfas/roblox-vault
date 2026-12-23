-- ReplicatedStorage/Shared/KaiData (ModuleScript) - 2026-12-22
-- Every number of Sukuna's cuts: Dismantle, Cleave and the Dismantle that ends his M1 combo. Read by server and clients.
-- Damage is BEFORE the event's boss multiplier. Studs are at scale 1; widths and reach grow with his body (x scale), ranges do not.
-- Times are seconds of the Blender clips in Shared.SukunaClips (60 frames a second): change a clip and its times here together.

local Workspace = game:GetService("Workspace")
local Clips = require(script.Parent:WaitForChild("SukunaClips"))
local Kai = {}

-- 1: Dismantle - a freestyle: eight cuts on the move (two backflips, a spin), then one huge one he hurls like something heavy.
-- He turns to the mouse the whole time; every cut leaves in the direction he faces at that moment.
Kai.Dismantle = {
	Id = "Dismantle",
	Cooldown = 8,
	Windup = 18 / 60, -- the first cut
	Length = 256 / 60,
	Free = 224 / 60, -- from here on he can walk (and cast) again; the laugh plays on if he stays where he is
	-- the eight small ones
	Damage = 3,
	Range = 90,
	Speed = 184, -- studs / s (it hits when the cut really gets there)
	HalfWidth = 3, -- x scale
	Height = 10, -- x scale
	Stun = 0.16, -- just enough to be felt: nobody is locked in place by the whole barrage
	-- the thrown one
	Great = { Damage = 14, Range = 120, Speed = 132, HalfWidth = 7, Height = 14, Stun = 0.6, Knockback = 52, KnockUp = 22 },
	-- t = when it leaves his hand, roll = how it is tilted (degrees, + = rises to his right), turn = how far off his aim, limb = the hand
	Cuts = {
		{ t = 18 / 60, roll = 30, turn = 0, limb = "Right Arm" },
		{ t = 32 / 60, roll = -28, turn = 0, limb = "Left Arm" },
		{ t = 50 / 60, roll = 84, turn = -4, limb = "Right Arm" }, -- going up into the first flip
		{ t = 69 / 60, roll = -66, turn = 4, limb = "Left Arm" }, -- coming out of it
		{ t = 95 / 60, roll = -7, turn = -7, limb = "Right Arm" }, -- the spin
		{ t = 104 / 60, roll = 17, turn = 7, limb = "Left Arm" },
		{ t = 124 / 60, roll = 98, turn = 4, limb = "Left Arm" }, -- up into the second flip
		{ t = 146 / 60, roll = 58, turn = -4, limb = "Right Arm" },
		{ t = 198 / 60, roll = 36, turn = 0, limb = "Right Arm", great = true },
	},
	Fan = 16, -- phase 2: every small cut brings a second one this many degrees to one side (left, right, left ...), the big one goes out in threes
	Hop = { { 47 / 60, 79 / 60, 10.5 }, { 121 / 60, 155 / 60, 11 } }, -- the backflips carry him backwards: from, to, studs / s (x scale)
	Grip = 158 / 60, -- both hands take hold of the big one
	AimTurn = 13, -- how fast he turns to the mouse
	AimSend = 1 / 30,
	Voice = { Id = "rbxassetid://115871587368972", Volume = 0.86, Length = 1.05 }, -- "Dismantle"
	-- Sounds, all public Creator Store audio. Seconds; Start = where in the file it begins, Length = how long it plays.
	Sound = {
		bed = { Id = "rbxassetid://136049626303351", Volume = 0.34, Start = 0.1, Length = 3.35, Fade = 0.5, Near = 34, Range = 420 }, -- the long Dismantle recording, under all of it (starts at BedAt)
		great = { Id = "rbxassetid://110594287267319", Volume = 1.15, Length = 3, Fade = 1, Near = 45, Range = 620 },
		boom = { Id = "rbxassetid://9125484743", Volume = 0.5, Length = 2.4, Fade = 1.1, Speed = 0.86, Near = 40, Range = 560 },
		crack = { Id = "rbxassetid://9118585250", Volume = 0.9, Length = 1.8, Fade = 0.8, Speed = 0.9, Near = 40, Range = 460 },
		rubble = { Id = "rbxassetid://9118692384", Volume = 0.6, Start = 0.35, Length = 1.6, Fade = 0.5 },
		heave = { Id = "rbxassetid://9120709001", Volume = 1, Start = 0.14, Length = 0.42, Fade = 0.12, Speed = 0.72 }, -- dragging it up over the shoulder
		strain = { Id = "rbxassetid://9117168648", Volume = 0.8, Start = 1.6, Length = 0.62, FadeIn = 0.12, Fade = 0.04 }, -- and holding it there
		travel = { Id = "rbxassetid://121196317531915", Volume = 0.4, Start = 0.05, Length = 0.8, Speed = 0.6 },
		flip = { Id = "rbxassetid://82654606765674", Volume = 0.7, Start = 0.08, Length = 0.62, Fade = 0.2 },
		land = { Id = "rbxassetid://9113475819", Volume = 0.8, Length = 0.5, Fade = 0.2, Speed = 1.25 },
	},
	BedAt = 0.2,
	-- the cut itself: four recordings of the same slash (id, loudest value measured), never the same one twice in a row
	Slash = { { 117176096891525, 95 }, { 88908160423434, 101 }, { 127193931874619, 99 }, { 109867626056323, 103 } },
	SlashVolume = 1,
	HitSound = { Id = "rbxassetid://80056360794790", Volume = 0.6, Start = 0.06, Length = 0.9, Fade = 0.4, Near = 24, Range = 260 },
}

-- 2: Cleave - a rush at the one he points at; his arm comes up like an uppercut, takes the throat, cuts them apart, tosses them away.
Kai.Cleave = {
	Id = "Cleave", Cooldown = 9, Range = 58, MaxHeight = 8, -- (Range and MaxHeight = SukunaData.Cleave: the red outline under the mouse reads those)
	Speed = 158, Cuts = 8, CutGap = 0.105, CutDamage = 3,
	Gap = 2.62, -- how close the rush brings him (x scale)
	Catch = 7 / 60, -- the hand is at the throat this long after the rush ends
	Grip = 0.683, -- first cut (he looks them over until then: as long as the grab sound)
	Toss = 112 / 60, -- the hand opens
	Free = 126 / 60, -- he can walk (and cast) again
	Length = 160 / 60,
	ThrowDamage = 10,
	-- the toss, seen from him: studs / s to his right, forward, up (x the root of his scale: about as fast as his hand really moves);
	-- Spin = how the body turns over (radians / s, same axes)
	Fling = { Right = 38, Forward = 8, Up = 22 },
	Spin = { Right = -5, Forward = 9, Up = -5 },
	Lead = 0.15, -- the server lets go this much earlier than the screens show it, so the way he flies has arrived when the hand opens
	Down = 1.35, -- seconds the body is only physics; then they pick themselves up (Shared.Ragdoll)
	Sound = {
		toss = { Id = "rbxassetid://127385391673824", Volume = 1.5, Start = 0.05, Length = 0.6, Fade = 0.2 },
		fall = { Id = "rbxassetid://9113473249", Volume = 1.1, Length = 1, Fade = 0.4, Near = 24, Range = 220 },
		bones = { Id = "rbxassetid://9113542694", Volume = 0.6, Start = 0.05, Length = 0.8, Fade = 0.3 },
		hush = { Id = "rbxassetid://139459003161851", Volume = 0.4, Start = 0.08, Length = 0.55, Speed = 0.86 }, -- one heartbeat while he looks at them
	},
}

-- the last hit of his M1 combo, a backflipping slash: his left hand rips a cut up from the floor and the same swing takes him over
-- backwards. Damage and stun stay the finisher's (Config.Combat.ClassDamage.Sukuna[4], StunTime); only the reach is new.
Kai.M1 = {
	Range = 30, Speed = 170, HalfWidth = 2.8, Height = 9, Roll = 82, Half = 4.4,
	-- seconds of that clip (frame 90 of clips/SukunaM1.blend = 0)
	Rip = 9 / 60, -- the hand starts up from the floor (the cut leaves it at 14 / 60)
	Flip = { 11 / 60, 44 / 60, 10 }, -- carried backwards from, to (the end of it is a skid), studs / s (x scale)
	Land = 39 / 60,
	Again = 1.97, -- from this hit until a new combo can start
}

-- ------------------------------------------------------------ where a cut goes: the server decides with this, the screens draw with it
local FLAT = Vector3.new(1, 0, 1)
local EFFECTS = { SukunaWheel = true, MoveFXRuntime = true, SFXRuntime = true, GarudaFX = true, MaiGunRuntime = true }
function Kai.Skip(c) -- what a cut never touches: himself and drawn effects
	local list = { c }
	for _, w in Workspace:GetChildren() do if EFFECTS[w.Name] then table.insert(list, w) end end
	return list
end
local function modelOf(part)
	local m = part and part:FindFirstAncestorOfClass("Model")
	while m and not m:FindFirstChildOfClass("Humanoid") and m.Parent and m.Parent ~= Workspace do m = m.Parent:FindFirstAncestorOfClass("Model") end
	return m and m:FindFirstChildOfClass("Humanoid") and m or nil
end
-- where his root is when he stands on the ground under p (nil: no ground there)
function Kai.Stand(p, s, skip)
	local rp = RaycastParams.new()
	rp.RespectCanCollide = true
	rp.FilterDescendantsInstances = skip
	local hit = Workspace:Raycast(p + Vector3.yAxis * 1.5 * s, -Vector3.yAxis * 8 * s, rp)
	return hit and Vector3.new(p.X, hit.Position.Y + 3 * s, p.Z)
end
-- how far a straight line gets before a wall stops it (people are not walls)
function Kai.Reach(c, origin, dir, range, skip)
	local rp = RaycastParams.new()
	rp.RespectCanCollide = true
	skip = table.clone(skip or Kai.Skip(c))
	for _ = 1, 8 do
		rp.FilterDescendantsInstances = skip
		local hit = Workspace:Raycast(origin, dir * range, rp)
		if not hit then return range end
		local m = modelOf(hit.Instance)
		if not m then return hit.Distance end
		table.insert(skip, m)
	end
	return range
end
-- living enemies whose root is between a and b studs along the line, nearest first: { model, t }. may(model) = can he be hit at all
function Kai.Line(c, origin, dir, a, b, halfWidth, height, may, skip)
	local params = OverlapParams.new()
	params.FilterDescendantsInstances = skip or Kai.Skip(c)
	local seen, out = {}, {}
	for _, part in Workspace:GetPartBoundsInBox(CFrame.lookAt(origin + dir * (a + b) / 2, origin + dir * (b + 1)), Vector3.new(halfWidth * 2 + 6, height, b - a + 4), params) do
		local m = modelOf(part)
		if m and m ~= c and not seen[m] then
			seen[m] = true
			local h, r = m:FindFirstChildOfClass("Humanoid"), m:FindFirstChild("HumanoidRootPart")
			if h.Health > 0 and r and may(m) then
				local rel = r.Position - origin
				local t = rel:Dot(dir)
				if t >= a - 1.5 and t <= b + 1 and ((rel - dir * t) * FLAT).Magnitude <= halfWidth + 1.5 and math.abs(rel.Y) <= height / 2 then
					table.insert(out, { model = m, t = math.max(t, 0) })
				end
			end
		end
	end
	table.sort(out, function(x, y) return x.t < y.t end)
	return out
end
-- everyone the last hit of his M1 combo gets to
function Kai.M1Line(c, root, may)
	local M, s, dir = Kai.M1, c:GetScale(), (root.CFrame.LookVector * FLAT).Unit
	local skip = Kai.Skip(c)
	return Kai.Line(c, root.Position, dir, 0, Kai.Reach(c, root.Position, dir, M.Range, skip), M.HalfWidth * s, M.Height * s, may, skip)
end

-- how the body hangs from his fist t seconds into Cleave (from the Blender file): which way it is turned, and where the fist is,
-- both in the space of his HumanoidRootPart at scale 1
local rows, fps = Clips.Hold.Rows, Clips.Hold.Fps
local function frame(r)
	return CFrame.Angles(math.rad(r[5]), math.rad(r[6]), math.rad(r[7])), Vector3.new(r[2], r[3], r[4])
end
function Kai.Held(t)
	local f = t * fps
	if f <= rows[1][1] then return frame(rows[1]) end
	for i = 2, #rows do
		if f <= rows[i][1] then
			local a, b = rows[i - 1], rows[i]
			local u = (f - a[1]) / (b[1] - a[1])
			local ra, ha = frame(a)
			local rb, hb = frame(b)
			return ra:Lerp(rb, u), ha:Lerp(hb, u)
		end
	end
	return frame(rows[#rows])
end
-- the held body's own HumanoidRootPart: his root, his scale, their scale
function Kai.HeldAt(t, root, s, theirs)
	local turn, hand = Kai.Held(t)
	local cf = root * CFrame.new(hand * s) * turn
	return cf * CFrame.new(-Clips.Hold.Throat * theirs)
end

-- 3: Flame Arrow, ONLY THE WIND-UP: the animation (SukunaClips.Flame, Blender fuga8.py) and the fire between his hands (Shared.FugaForge).
-- Aim, flight, blast, damage and cooldown stay where they were (SukunaData.Flame, SukunaService, FugaFX). New = false puts the old wind-up back.
Kai.Flame = {
	New = true,
	Look = "solid", -- "solid" = fire like lava (as it was), "clear" = see-through fire and the arrow of light
	Clear = 0.46, -- how see-through "clear" is: 0 solid, 1 gone
	Windup = 6.1, -- seconds until he lets go (the first one: 2.1). Animation, fire and sounds all stretch with it
	Last = 366, -- the frame of the animation he lets go on
	Ignite = 22, Clap = 96, Beat = { 150, 190 }, Crush = 226, Snap = 252, Rope = 256, Nock = 322, Glint = 346, -- frames
	Voice = 0.77, -- "Fuga" starts this long before the release, so that "ga" lands on it
	-- recordings that were already in his moves
	Clap_ = { Id = "rbxassetid://9125616715", Volume = 0.42, Start = 0.17, Length = 1, Fade = 0.6, Speed = 0.95 }, -- the palm comes down on the fire
	Grow_ = { Id = "rbxassetid://1837834257", Volume = 0.24, Start = 0.98, Length = 2.46, FadeIn = 0.9, Fade = 0.04 }, -- the ball: reversed noise that rises and stops dead when it is crushed
	Beat_ = { Id = "rbxassetid://139459003161851", Volume = 0.4, Start = 0.08, Length = 0.6, Speed = 0.72 }, -- it beats
	Press_ = { Id = "rbxassetid://9117168648", Volume = 0.36, Start = 1.3, Length = 0.46, FadeIn = 0.08, Fade = 0.04 }, -- he crushes it
	Snap_ = { Id = "rbxassetid://9125484743", Volume = 0.42, Length = 1.5, Fade = 1, Speed = 0.95, Range = 460 }, -- all of it in one point
}
-- the server and every screen read the wind-up from SukunaData: put ours in (called once at start-up, KaiMain / KaiClient)
function Kai.FlameTimes(flame)
	local F = Kai.Flame
	if not F.New then return end
	local frame = F.Windup / F.Last
	flame.Windup, flame.Ignite, flame.Nock, flame.FugaAt = F.Windup, F.Ignite * frame, F.Nock * frame, F.Windup - F.Voice
	local bed = flame.Sound and flame.Sound.Layers and flame.Sound.Layers.bed
	if bed then bed.Length = F.Windup end
end

return Kai
