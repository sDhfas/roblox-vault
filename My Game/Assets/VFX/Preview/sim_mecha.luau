SIM = { class = "Mechamaru", clips = "BlenderMecha", fx = "MechaFX", data = "MechaData" }
for _ = 1, 5 do frame(1 / 60) end
run("cannon", {
	{ 0, "Cannon", { id = "UltraCannon", dir = AHEAD, aim = true, windup = 0.5 } },
	{ 0.5, "CannonShot", { origin = ORIGIN, dir = AHEAD } },
	{ 0.6, "CannonHit", { pos = ORIGIN + AHEAD * 23, dir = AHEAD, victims = {}, why = "hit" } },
}, { 0.1, 0.24, 0.45, 0.517, 0.55, 0.617, 0.667, 0.72, 0.8, 1 })
local spots = {}
for i, o in D.Missiles.Spots do spots[i] = v3(o[1], 0, -24 + o[2]) end
local ev = { { 0, "Missiles", { id = "MissileBarrage", dir = AHEAD, aim = true } } }
for i = 1, 5 do table.insert(ev, { 0.45 + (i - 1) * 0.12, "Missile", { i = i, pos = spots[i], normal = v3(0, 1, 0), time = 0.8 } }) end
for i = 1, 5 do table.insert(ev, { 1.25 + (i - 1) * 0.12, "MissileHit", { i = i, pos = spots[i], normal = v3(0, 1, 0), victims = {} } }) end
table.sort(ev, function(a, b) return a[1] < b[1] end)
run("missiles", ev, { 0.3, 0.42, 0.55, 0.7, 0.85, 1, 1.15, 1.27, 1.33, 1.45, 1.6, 1.8 })
run("pulse", {
	{ 0, "Pulse", { id = "RepulsionBlast", dir = AHEAD, aim = true } },
	{ 0.4, "PulseOut", { at = v3(0, 0, 0), victims = {} } },
}, { 0.15, 0.3, 0.39, 0.42, 0.45, 0.5, 0.56, 0.65 })
run("max", {
	{ 0, "Max", { id = "MaximumCannon", dir = AHEAD, aim = true } },
	{ 1.5, "MaxBeam", { origin = ORIGIN, dir = AHEAD, len = 70, normal = v3(0, 0, 1) } },
}, { 0.3, 0.66, 0.8, 1, 1.25, 1.45, 1.517, 1.55, 1.65, 1.8, 2.1, 2.3, 2.5, 2.8 })
-- his four punches, only the body and the gauntlet (the hits are drawn by the game's own CombatController)
DUMMY(-4.6)
run("m1", {
	{ 0.1, function() ANIM = { n = "MechaM1", t0 = NOW } end },
	{ 0.55, function() ANIM = { n = "MechaM2", t0 = NOW } end },
	{ 1, function() ANIM = { n = "MechaM3", t0 = NOW } end },
	{ 1.45, function() ANIM = { n = "MechaM4", t0 = NOW } end },
}, { 0.2, 0.3, 0.4, 0.65, 0.75, 0.85, 1.1, 1.2, 1.3, 1.6, 1.7, 1.8, 1.9, 2.1, 2.4 })
print(#OUT .. " lines")
for _, l in OUT do print(l) end
