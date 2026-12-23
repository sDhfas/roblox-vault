SIM = { class = "RyuIshigori", clips = "BlenderRyu", fx = "RyuFX", data = "RyuData" }
for _ = 1, 5 do frame(1 / 60) end
run("granite", {
	{ 0, "Wind", { id = "GraniteBlast", dir = AHEAD, aim = true, windup = 0.55 } },
	{ 0.55, "Beam", { id = "GraniteBlast", origin = ORIGIN, dir = AHEAD, len = 23, k = 1 } },
}, { 0.15, 0.3, 0.5, 0.567, 0.6, 0.65, 0.75, 0.9, 1, 1.15, 1.4 })
run("charged", {
	{ 0, "Charge", { id = "ChargedBeam", dir = AHEAD, aim = true } },
	{ 2, "Let", { id = "ChargedBeam", k = 1 } },
	{ 2.14, "Beam", { id = "ChargedBeam", origin = ORIGIN, dir = AHEAD, len = 70, k = 1, normal = v3(0, 0, 1) } },
}, { 0.3, 0.8, 1.3, 1.9, 2.02, 2.1, 2.157, 2.2, 2.3, 2.5, 2.7, 2.9, 3.2 })
local shots = { { 0, "Volley", { id = "EnergyBarrage", dir = AHEAD, aim = true } } }
for i, a in D.Barrage.Angles do table.insert(shots, { 0.42 + (i - 1) * 0.17, "Shot", { i = i, origin = ORIGIN, dir = CFrame.Angles(0, math.rad(a), 0) * AHEAD } }) end
for i, a in D.Barrage.Angles do table.insert(shots, { 0.42 + (i - 1) * 0.17 + 0.12, "ShotHit", { i = i, pos = ORIGIN + CFrame.Angles(0, math.rad(a), 0) * AHEAD * 23, dir = AHEAD } }) end
table.sort(shots, function(a, b) return a[1] < b[1] end)
run("barrage", shots, { 0.2, 0.38, 0.45, 0.52, 0.62, 0.69, 0.8, 0.95, 1.12, 1.25, 1.5 })
run("max", {
	{ 0, "Wind", { id = "MaximumGraniteBlast", dir = AHEAD, aim = true } },
	{ 1.35, "Beam", { id = "MaximumGraniteBlast", origin = ORIGIN, dir = AHEAD, len = 70, normal = v3(0, 0, 1), k = 1 } },
}, { 0.3, 0.6, 0.9, 1.2, 1.33, 1.37, 1.4, 1.5, 1.65, 1.9, 2.1, 2.25, 2.5, 2.8 })
DUMMY(-4.6)
run("m1", { { 0.1, clip("RyuM1") }, { 0.56, clip("RyuM2") }, { 1.02, clip("RyuM3") }, { 1.52, clip("RyuHeadbutt") } }, { 0.2, 0.32, 0.4, 0.66, 0.79, 0.87, 1.12, 1.25, 1.33, 1.67, 1.77, 2.0, 2.4 })
print(#OUT .. " lines")
for _, l in OUT do print(l) end
