-- ReplicatedStorage/Shared/SukunaWorldCut (ModuleScript, rows GENERATED from vault Assets/Animation/wcs_core.py v3, 2026-12-21)
-- Ryomen Sukuna's World Cutting Slash cast, R6, 60 fps, authored in real time from the Roblox reference: a deep lunge with one arm
-- cocked high ("Scale of the Dragon"), a hard recoil that tears the hand down to his left hip ("Recoil"), a fold over that hip
-- ("Twin Meteors") that only winds tighter, then a whole-body draw cut that carries him through onto the other foot.
-- t = 0 is the server's WorldWindup. The rows are stretched to SukunaData.World (chant times, Windup), so the beats always land.
-- Columns: frame, root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p (RigAnimator space, unscaled). Only the
-- frames a straight line could not stand in for are kept. Both feet are solved per frame, so they do not slide.
local FPS = 60
local CUT = 270
local BEATS = { 7, 73, 139 }
local HOLD = { 152, 262 } -- "Twin Meteors" is set; from here he holds and trembles until the draw
local ROWS = {
--ROWS--
}

local V3 = Vector3.new
local world = require(script.Parent:WaitForChild("SukunaData")).World
local frames = { 0, BEATS[1], BEATS[2], BEATS[3], HOLD[1], HOLD[2], CUT }
local seconds = { 0, world.Chant[1].At, world.Chant[2].At, world.Chant[3].At, world.Chant[3].At + (HOLD[1] - BEATS[3]) / FPS,
	world.Windup - (CUT - HOLD[2]) / FPS, world.Windup }
local function timeAt(frame)
	for i = 2, #frames do
		if frame <= frames[i] then
			return seconds[i - 1] + (frame - frames[i - 1]) / (frames[i] - frames[i - 1]) * (seconds[i] - seconds[i - 1])
		end
	end
	return world.Windup + (frame - CUT) / FPS
end
local function smooth(x) x = math.clamp(x, 0, 1) return x * x * (3 - 2 * x) end

local cache = {}
-- returns a baked RigAnimator clip for a character of the given scale
return function(scale)
	scale = scale or 1
	if cache[scale] then return cache[scale] end
	local keys = {}
	local t0, t1 = timeAt(HOLD[1]), timeAt(HOLD[2])
	local function add(t, f)
		-- alive on top of the baked rows: he breathes, and the held coil shakes harder and harder, dead still the instant he moves
		local br = 0.7 * math.sin(t * 2 * math.pi * 0.55) * smooth((t - 0.3) / 0.3) * (1 - smooth((t - t1 + 0.15) / 0.15))
		local q = t > t0 and t < t1 and ((t - t0) / (t1 - t0)) ^ 2 or 0
		table.insert(keys, { t = t, ease = "linear", pose = {
			root = { f[2] + br, f[3], f[4] + 0.35 * q * math.sin(t * 41), p = V3(f[5], f[6], f[7]) * scale },
			neck = { f[8] - 0.5 * br, f[9], f[10] },
			rarm = { f[11] + q * math.sin(t * 47), f[12], f[13] + 0.5 * q * math.sin(t * 78) },
			larm = { f[14] + 0.9 * q * math.sin(t * 53 + 1), f[15], f[16] },
			rleg = { f[17], f[18], f[19], p = V3(f[23], f[24], f[25]) * scale },
			lleg = { f[20], f[21], f[22], p = V3(f[26], f[27], f[28]) * scale },
		} })
	end
	for i, f in ROWS do
		local t = timeAt(f[1])
		add(t, f)
		local g = ROWS[i + 1]
		local span = g and timeAt(g[1]) - t or 0
		local n = math.floor(span * 40) -- fill the long holds, so breath and tremble can move
		for k = 1, n - 1 do
			local u, m = k / n, {}
			for c = 1, 28 do m[c] = f[c] + (g[c] - f[c]) * u end
			add(t + span * u, m)
		end
	end
	local events = { { t = timeAt(CUT), name = "cut" } }
	for k, b in BEATS do table.insert(events, { t = timeAt(b), name = "chant" .. k }) end
	local clip = {
		baked = true, keys = keys, events = events, length = timeAt(ROWS[#ROWS][1]), fadeIn = 0.06, fadeOut = 0.22,
		mask = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 },
		cut = timeAt(CUT), beats = { timeAt(BEATS[1]), timeAt(BEATS[2]), timeAt(BEATS[3]) },
	}
	cache[scale] = clip
	return clip
end
