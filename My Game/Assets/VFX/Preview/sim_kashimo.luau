SIM = { class = "HajimeKashimo", clips = "BlenderKashimo", fx = "KashimoFX", data = "KashimoData" }
for _ = 1, 5 do frame(1 / 60) end
run("bolt", {
	{ 0, "Bolt", { id = "LightningBolt", dir = AHEAD, aim = true } },
	{ 0.3, "BoltShot", { origin = ORIGIN, dir = AHEAD } },
	{ 0.39, "BoltHit", { pos = ORIGIN + AHEAD * 23, dir = AHEAD, victims = { dummy }, why = "hit" } },
}, { 0.12, 0.22, 0.29, 0.317, 0.35, 0.4, 0.45, 0.55, 0.7, 0.9 })
run("wave", {
	{ 0, "Wave", { id = "ElectricShockwave", dir = AHEAD, aim = true } },
	{ 0.52, "WaveOut", { at = v3(0, 0, 0), dir = AHEAD } },
}, { 0.1, 0.2, 0.3, 0.4, 0.5, 0.537, 0.58, 0.63, 0.7, 0.8, 0.95, 1.2 })
run("staff", {
	{ 0, "Staff", { id = "ChargedStaffThrow", dir = AHEAD, aim = true } },
	{ 0.45, "StaffShot", { origin = ORIGIN, dir = AHEAD } },
	{ 0.63, "StaffLand", { pos = ORIGIN + AHEAD * 23, dir = AHEAD, victims = { dummy }, why = "hit" } },
}, { 0.1, 0.2, 0.3, 0.42, 0.467, 0.52, 0.58, 0.65, 0.72, 0.85, 1, 1.15, 1.3, 1.4, 1.5, 1.7 })
local ev = { { 0, "Storm", { id = "LightningBurst" } } }
local spots = { v3(0, 0, -24), v3(1.4, 0, -23), v3(-1.6, 0, -25), v3(0.6, 0, -25.4), v3(7, 0, -16) }
for i = 1, 5 do
	table.insert(ev, { 1.1 + (i - 1) * 0.17 - 0.6, "Mark", { i = i, pos = spots[i], normal = v3(0, 1, 0), time = 0.6 } })
	table.insert(ev, { 1.1 + (i - 1) * 0.17, "Strike", { i = i, pos = spots[i], normal = v3(0, 1, 0), victims = {}, last = i == 5 } })
end
table.sort(ev, function(a, b) return a[1] < b[1] end)
run("storm", ev, { 0.2, 0.45, 0.7, 0.95, 1.09, 1.12, 1.18, 1.28, 1.36, 1.46, 1.63, 1.8, 1.95, 2.2, 2.6 })
DUMMY(-4.6)
run("m1", { { 0.1, clip("KashimoM1") }, { 0.55, clip("KashimoM2") }, { 0.98, clip("KashimoM3") }, { 1.47, clip("KashimoKick") } }, { 0.17, 0.27, 0.34, 0.6, 0.73, 0.8, 1.1, 1.2, 1.27, 1.6, 1.74, 1.9, 2.4 })
print(#OUT .. " lines")
for _, l in OUT do print(l) end
