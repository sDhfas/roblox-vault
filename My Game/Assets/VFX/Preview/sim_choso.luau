SIM = { class = "Choso", clips = "BlenderChoso", fx = "ChosoFX", data = "ChosoData" }
for _ = 1, 5 do frame(1 / 60) end
run("pierce", {
	{ 0, "Pierce", { id = "ChosoPiercing", dir = AHEAD, aim = true } },
	{ 0.5, "PierceShot", { origin = ORIGIN, dir = AHEAD } },
	{ 0.545, "PierceHit", { pos = ORIGIN + AHEAD * 23, dir = AHEAD, victims = { dummy }, why = "hit" } },
}, { 0.12, 0.24, 0.36, 0.48, 0.517, 0.55, 0.6, 0.7, 0.85, 1.1 })
local ev = { { 0, "Nova", { id = "Supernova", dir = AHEAD, aim = true } } }
for i = 1, 5 do
	local from = BASE * D.Sphere(i).Position
	local ways = {}
	for n = 1, 4 do ways[n] = D.Shot({ Position = v3(0, 3, 0) }, AHEAD, from, n) end
	table.insert(ev, { 0.7 + (i - 1) * 0.09, "NovaBurst", { i = i, from = from, ways = ways } })
end
run("nova", ev, { 0.15, 0.3, 0.45, 0.6, 0.69, 0.72, 0.78, 0.85, 0.93, 1.02, 1.12, 1.25, 1.5 })
run("meteor", {
	{ 0, "Meteor", { id = "BloodMeteorite", dir = AHEAD, aim = true } },
	{ 0.5, "MeteorShot", { origin = ORIGIN, dir = AHEAD } },
	{ 0.66, "MeteorHit", { pos = ORIGIN + AHEAD * 23, dir = AHEAD, victims = { dummy }, why = "hit" } },
}, { 0.12, 0.25, 0.38, 0.48, 0.517, 0.57, 0.63, 0.68, 0.74, 0.85, 1, 1.3 })
run("wave", {
	{ 0, "Wave", { id = "BloodWave", dir = AHEAD, aim = true } },
	{ 0.75, "WaveGo", { at = v3(0, 0, 0), dir = AHEAD, len = 55 } },
	{ 1.13, "WaveHit", { victims = { dummy }, dir = AHEAD, time = 2 } },
}, { 0.15, 0.35, 0.55, 0.73, 0.78, 0.86, 0.95, 1.1, 1.3, 1.5, 1.7, 1.9, 2.2 })
DUMMY(-4.6)
run("m1", { { 0.1, clip("ChosoM1") }, { 0.55, clip("ChosoM2") }, { 1, clip("ChosoM3") }, { 1.45, clip("ChosoM4") } }, { 0.2, 0.3, 0.4, 0.65, 0.75, 0.85, 1.1, 1.2, 1.3, 1.6, 1.7, 1.8, 1.9, 2.1, 2.4 })
print(#OUT .. " lines")
for _, l in OUT do print(l) end
