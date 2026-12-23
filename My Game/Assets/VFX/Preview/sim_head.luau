-- ---------------------------------------------------------------- stand-ins for the big shared modules (looks of a hit, sounds)
module("SFX", function() return { Play = function() end, At = function() end } end)
module("FireMesh", function() return setmetatable({}, { __index = function() return function() return nil end end }) end)
module("MoveVFX", function() return { H = { shake = function() end, highlight = function() end } } end)
module("TargetCircle", function()
	return { Warn = function(pos, _, r, time)
		local list = {}
		for i = 1, 28 do
			local a = i / 28 * 6.283
			local p = Instance.new("Part")
			p.Size, p.Color, p.Material = v3(r * 0.2, 0.08, 0.3), Color3.fromRGB(255, 30, 20), Enum.Material.Neon
			p.CFrame = CFrame.lookAt(pos + v3(math.cos(a) * r, 0.1, math.sin(a) * r), pos + v3(0, 0.1, 0))
			p.Parent = workspace
			table.insert(list, p)
		end
		local function off() for _, p in list do p:Destroy() end list = {} end
		task.delay(time, off)
		return off
	end }
end)
local STOP = 24
module("Projectile", function()
	return { Fly = function(_, origin, dir, cfg, _, alive, onStep)
		local gone = 0
		while gone < math.min(STOP, cfg.Range) do
			task.wait()
			if not alive() then return nil, origin + dir * gone, "cancel" end
			gone = math.min(gone + cfg.Speed / 60, STOP, cfg.Range)
			onStep(origin + dir * gone, gone)
		end
		return nil, origin + dir * gone, "hit"
	end }
end)
local ANIM
module("ReggieFX", function()
	local Kit, groups = {}, {}
	function Kit.since(t) return math.clamp(NOW - (t or NOW), 0, 2) end
	function Kit.keep(_, group, fn)
		groups[group] = groups[group] or {}
		local list, e = groups[group], { fn = fn }
		table.insert(list, e)
		return function() local i = table.find(list, e) if i then table.remove(list, i) fn() end end
	end
	function Kit.clear(_, group) local l = groups[group] or {} groups[group] = {} for _, e in l do e.fn() end end
	function Kit.play(_, clip) for n, c in require(SIM.clips) do if c == clip then ANIM = { n = n, t0 = NOW } end end end
	function Kit.stopClip() ANIM = nil end
	function Kit.hand(c, side) return { Position = (c[side .. " Arm"].CFrame * CFrame.new(0, -1, 0)).Position } end
	function Kit.stopsAt() return function() return false end end
	function Kit.chunks() end
	function Kit.flinch() end
	return { Kit = Kit }
end)
-- ---------------------------------------------------------------- him and the one he shoots at
local char = inst("Model")
char.Name, char.Parent = "Me", workspace
me.Character = char
local SIZE = { HumanoidRootPart = v3(2, 2, 1), Torso = v3(2, 2, 1), Head = v3(1.2, 1.2, 1.2), ["Right Arm"] = v3(1, 2, 1), ["Left Arm"] = v3(1, 2, 1), ["Right Leg"] = v3(1, 2, 1), ["Left Leg"] = v3(1, 2, 1) }
local REST = { HumanoidRootPart = CFrame.new(), Torso = CFrame.new(), Head = CFrame.new(0, 1.6, 0), ["Right Arm"] = CFrame.new(1.5, 0, 0), ["Left Arm"] = CFrame.new(-1.5, 0, 0), ["Right Leg"] = CFrame.new(0.5, -2, 0), ["Left Leg"] = CFrame.new(-0.5, -2, 0) }
local BASE = CFrame.new(0, 3, 0)
LIMB = function(n)
	local clip = ANIM and POSES[ANIM.n]
	if clip and n ~= "HumanoidRootPart" then
		local f = clip[math.clamp(math.floor((NOW - ANIM.t0) * 60 + 0.5) + 1, 1, #clip)]
		local m = f[n]
		return BASE * cf(table.unpack(m))
	end
	return BASE * REST[n]
end
for n, s in SIZE do
	local p = inst("Part")
	p.Name, p.Size, p.Transparency = n, s, n == "HumanoidRootPart" and 1 or 0
	p.Color = (n == "Head") and Color3.fromRGB(214, 196, 178) or n:find("Leg") and Color3.fromRGB(34, 34, 44) or Color3.fromRGB(176, 180, 204)
	rawset(p, "_limb", n)
	p.Parent = char
	if n == "HumanoidRootPart" then char.PrimaryPart = p end
end
me:SetAttribute("Class", SIM.class)
local dummy = inst("Model")
dummy.Parent = workspace
for n, s in SIZE do if n ~= "HumanoidRootPart" then local p = inst("Part") p.Name, p.Size, p.CFrame, p.Color, p.Parent = n, s, CFrame.new(0, 3, -24) * REST[n], Color3.fromRGB(150, 128, 112), dummy end end
local function DUMMY(z) for _, p in dummy:GetChildren() do p.CFrame = CFrame.new(0, 3, z) * CFrame.Angles(0, math.pi, 0) * REST[p.Name] end end -- closer, looking at him (for punches)

local FX = require(SIM.fx)
local D = require(SIM.data)
if FX.Watch then FX.Watch() end
local AHEAD = v3(0, 0, -1)
local ORIGIN = v3(0, 3.5, 0)
local function clip(n) return function() ANIM = { n = n, t0 = NOW } end end
-- one cast: what the server would send, and the moments to keep
local function run(name, events, shots)
	if FILM then -- (every 60th of a second instead of a few moments)
		local last = shots[#shots]
		shots = {}
		for k = 0, math.floor(last * 60) + 12 do shots[k + 1] = k / 60 end
	end
	local t0, e, s = NOW, 1, 1
	if not FILM then snapshot(name .. " rest") end
	while e <= #events or s <= #shots do
		while e <= #events and NOW - t0 >= events[e][1] - 1e-6 do
			local d = events[e][3]
			if type(events[e][2]) == "function" then events[e][2]()
			else
				d.t0 = NOW
				FX.Handle(events[e][2], char, d)
			end
			e += 1
		end
		if s <= #shots and NOW - t0 >= shots[s] - 1e-6 then snapshot(name) s += 1 end
		frame(1 / 60)
	end
	for _ = 1, 260 do frame(1 / 60) end
	ANIM = nil
	local n = 0
	for _, p in workspace:GetDescendants() do if p.ClassName == "Part" and p.Transparency < 1 and p.CFrame[2] < 200 then n += 1 end end
	print(name .. ": visible parts after it is over " .. n)
end
