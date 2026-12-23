--!nocheck
-- A very small Roblox: enough of Vector3, CFrame, Color3, Instance, task and the services to run the effect modules (Shared.*FX) outside Studio and write down
-- every block they draw. build.py puts the real sources behind this file, sim.luau plays a cast, draw.py makes pictures out of the blocks.
local NOW, OUT = 0, {}
local os = setmetatable({ clock = function() return NOW end }, { __index = os })
local rawtype = type
-- ---------------------------------------------------------------- Vector3
local V3, V3m = {}, {}
local function v3(x, y, z) return setmetatable({ x or 0, y or 0, z or 0 }, V3) end
V3.__index = function(t, k)
	if k == "X" then return t[1] elseif k == "Y" then return t[2] elseif k == "Z" then return t[3]
	elseif k == "Magnitude" then return math.sqrt(t[1] ^ 2 + t[2] ^ 2 + t[3] ^ 2)
	elseif k == "Unit" then local m = math.sqrt(t[1] ^ 2 + t[2] ^ 2 + t[3] ^ 2) return v3(t[1] / m, t[2] / m, t[3] / m) end
	return V3m[k]
end
V3.__add = function(a, b) return v3(a[1] + b[1], a[2] + b[2], a[3] + b[3]) end
V3.__sub = function(a, b) return v3(a[1] - b[1], a[2] - b[2], a[3] - b[3]) end
V3.__unm = function(a) return v3(-a[1], -a[2], -a[3]) end
V3.__mul = function(a, b)
	if rawtype(a) == "number" then return v3(a * b[1], a * b[2], a * b[3]) elseif rawtype(b) == "number" then return v3(a[1] * b, a[2] * b, a[3] * b) end
	return v3(a[1] * b[1], a[2] * b[2], a[3] * b[3])
end
V3.__div = function(a, b) if rawtype(b) == "number" then return v3(a[1] / b, a[2] / b, a[3] / b) end return v3(a[1] / b[1], a[2] / b[2], a[3] / b[3]) end
V3.__eq = function(a, b) return a[1] == b[1] and a[2] == b[2] and a[3] == b[3] end
function V3m:Dot(b) return self[1] * b[1] + self[2] * b[2] + self[3] * b[3] end
function V3m:Cross(b) return v3(self[2] * b[3] - self[3] * b[2], self[3] * b[1] - self[1] * b[3], self[1] * b[2] - self[2] * b[1]) end
function V3m:Lerp(b, k) return self + (b - self) * k end
local Vector3 = { new = v3, zero = v3(0, 0, 0), one = v3(1, 1, 1), xAxis = v3(1, 0, 0), yAxis = v3(0, 1, 0), zAxis = v3(0, 0, 1) }
-- ---------------------------------------------------------------- CFrame: { x y z, r00 r01 r02 r10 r11 r12 r20 r21 r22 }
local CF, CFm = {}, {}
local function cf(...) return setmetatable({ ... }, CF) end
local function rotx(a) local c, s = math.cos(a), math.sin(a) return cf(0, 0, 0, 1, 0, 0, 0, c, -s, 0, s, c) end
local function roty(a) local c, s = math.cos(a), math.sin(a) return cf(0, 0, 0, c, 0, s, 0, 1, 0, -s, 0, c) end
local function rotz(a) local c, s = math.cos(a), math.sin(a) return cf(0, 0, 0, c, -s, 0, s, c, 0, 0, 0, 1) end
CF.__mul = function(a, b)
	if getmetatable(b) == V3 then
		return v3(a[1] + a[4] * b[1] + a[5] * b[2] + a[6] * b[3], a[2] + a[7] * b[1] + a[8] * b[2] + a[9] * b[3], a[3] + a[10] * b[1] + a[11] * b[2] + a[12] * b[3])
	end
	local r = { a[1] + a[4] * b[1] + a[5] * b[2] + a[6] * b[3], a[2] + a[7] * b[1] + a[8] * b[2] + a[9] * b[3], a[3] + a[10] * b[1] + a[11] * b[2] + a[12] * b[3] }
	for i = 0, 2 do for j = 0, 2 do r[4 + i * 3 + j] = a[4 + i * 3] * b[4 + j] + a[5 + i * 3] * b[7 + j] + a[6 + i * 3] * b[10 + j] end end
	return setmetatable(r, CF)
end
CF.__add = function(a, v) local r = table.clone(a) r[1] += v[1] r[2] += v[2] r[3] += v[3] return setmetatable(r, CF) end
CF.__sub = function(a, v) return a + (-v) end
CF.__index = function(t, k)
	if k == "Position" or k == "p" then return v3(t[1], t[2], t[3])
	elseif k == "X" then return t[1] elseif k == "Y" then return t[2] elseif k == "Z" then return t[3]
	elseif k == "Rotation" then return cf(0, 0, 0, t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])
	elseif k == "RightVector" or k == "XVector" then return v3(t[4], t[7], t[10])
	elseif k == "UpVector" or k == "YVector" then return v3(t[5], t[8], t[11])
	elseif k == "LookVector" then return v3(-t[6], -t[9], -t[12])
	elseif k == "ZVector" then return v3(t[6], t[9], t[12]) end
	return CFm[k]
end
function CFm:Inverse()
	local r = cf(0, 0, 0, self[4], self[7], self[10], self[5], self[8], self[11], self[6], self[9], self[12])
	local p = r * v3(-self[1], -self[2], -self[3])
	r[1], r[2], r[3] = p[1], p[2], p[3]
	return r
end
function CFm:ToObjectSpace(b) return self:Inverse() * b end
function CFm:ToWorldSpace(b) return self * b end
function CFm:PointToWorldSpace(v) return self * v end
function CFm:PointToObjectSpace(v) return self:Inverse() * v end
function CFm:VectorToWorldSpace(v) return self.Rotation * v end
function CFm:VectorToObjectSpace(v) return self.Rotation:Inverse() * v end
local CFrame = {}
local function fromMatrix(p, x, y, z) z = z or x:Cross(y) return cf(p[1], p[2], p[3], x[1], y[1], z[1], x[2], y[2], z[2], x[3], y[3], z[3]) end
CFrame.fromMatrix = fromMatrix
function CFrame.lookAt(at, to, up)
	local f = to - at
	if f.Magnitude < 1e-6 then return cf(at[1], at[2], at[3], 1, 0, 0, 0, 1, 0, 0, 0, 1) end
	local z = -(f.Unit)
	local x = (up or v3(0, 1, 0)):Cross(z)
	if x.Magnitude < 1e-4 then x = v3(1, 0, 0) end
	x = x.Unit
	return fromMatrix(at, x, z:Cross(x), z)
end
function CFrame.new(a, b, c, ...)
	if a == nil then return cf(0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1) end
	if getmetatable(a) == V3 then
		if b then return CFrame.lookAt(a, b) end
		return cf(a[1], a[2], a[3], 1, 0, 0, 0, 1, 0, 0, 0, 1)
	end
	if select("#", ...) >= 9 then return cf(a, b, c, ...) end
	return cf(a, b, c, 1, 0, 0, 0, 1, 0, 0, 0, 1)
end
function CFrame.Angles(x, y, z) return rotx(x) * roty(y) * rotz(z) end
CFrame.fromEulerAnglesXYZ = CFrame.Angles
function CFrame.fromAxisAngle(u, a)
	u = u.Unit
	local c, s, t = math.cos(a), math.sin(a), 1 - math.cos(a)
	local x, y, z = u[1], u[2], u[3]
	return cf(0, 0, 0, t * x * x + c, t * x * y - s * z, t * x * z + s * y, t * x * y + s * z, t * y * y + c, t * y * z - s * x, t * x * z - s * y, t * y * z + s * x, t * z * z + c)
end
CFrame.identity = CFrame.new()
function CFm:Lerp(b, k)
	local d = self.Rotation:Inverse() * b.Rotation
	local a = math.acos(math.clamp((d[4] + d[8] + d[12] - 1) / 2, -1, 1))
	local r = self.Rotation
	if a > 1e-4 then
		local ax = v3(d[11] - d[9], d[6] - d[10], d[7] - d[5])
		if ax.Magnitude > 1e-5 then r = r * CFrame.fromAxisAngle(ax, a * k) end
	end
	return r + self.Position:Lerp(b.Position, k)
end
-- ---------------------------------------------------------------- Color3 and small things
local C3 = {}
C3.__index = function(t, k) if k == "R" then return t[1] elseif k == "G" then return t[2] elseif k == "B" then return t[3] end return C3[k] end
local Color3 = { new = function(r, g, b) return setmetatable({ r or 0, g or 0, b or 0 }, C3) end }
function Color3.fromRGB(r, g, b) return Color3.new(r / 255, g / 255, b / 255) end
function C3:Lerp(b, k) return Color3.new(self[1] + (b[1] - self[1]) * k, self[2] + (b[2] - self[2]) * k, self[3] + (b[3] - self[3]) * k) end
C3.__eq = function(a, b) return a[1] == b[1] and a[2] == b[2] and a[3] == b[3] end
local Enum = setmetatable({}, { __index = function(_, k) return setmetatable({}, { __index = function(_, v) return v end }) end })
local function anything() return setmetatable({}, { __index = function(_, k) return k end }) end
local NumberRange, NumberSequence, ColorSequence, UDim2, UDim, TweenInfo = { new = anything }, { new = anything }, { new = anything }, { new = anything, fromScale = anything, fromOffset = anything }, { new = anything }, { new = anything }
local NumberSequenceKeypoint, ColorSequenceKeypoint, RaycastParams, OverlapParams = { new = anything }, { new = anything }, { new = function() return {} end }, { new = function() return {} end }
local Random = {}
Random.__index = Random
local SEED = 11
function Random.new(s) SEED = (SEED * 1103515245 + 12345) % 2147483648 return setmetatable({ s = s or SEED }, Random) end
function Random:n() self.s = (self.s * 1103515245 + 12345) % 2147483648 return (self.s // 7) % 1000003 / 1000003 end
function Random:NextNumber(a, b) a, b = a or 0, b or 1 return a + (b - a) * self:n() end
function Random:NextInteger(a, b) return math.min(b, a + math.floor((b - a + 1) * self:n())) end
function Random:NextUnitVector() while true do local v = v3(self:NextNumber(-1, 1), self:NextNumber(-1, 1), self:NextNumber(-1, 1)) local m = v.Magnitude if m > 0.1 and m < 1 then return v.Unit end end end
local function typeof(x)
	local m = getmetatable(x)
	if m == V3 then return "Vector3" elseif m == CF then return "CFrame" elseif m == C3 then return "Color3" elseif rawtype(x) == "table" and rawget(x, "ClassName") then return "Instance" end
	return rawtype(x)
end
-- ---------------------------------------------------------------- time
local threads, task = {}, {}
local function go(co, ...) local ok, err = coroutine.resume(co, ...) if not ok then print("ERROR " .. tostring(err)) end end
function task.spawn(fn, ...) if rawtype(fn) == "thread" then go(fn, ...) return fn end local co = coroutine.create(fn) go(co, ...) return co end
task.defer = task.spawn
function task.delay(t, fn, ...) local co, a = coroutine.create(fn), { ... } table.insert(threads, { at = NOW + (t or 0), co = co, a = a }) return co end
function task.wait(t) table.insert(threads, { at = NOW + (t or 0), co = coroutine.running(), a = { t or 0 } }) return coroutine.yield() end
function task.cancel() end
local function signal()
	local s = { list = {} }
	function s:Connect(fn) local c = { fn = fn, Connected = true } table.insert(self.list, c) function c:Disconnect() c.Connected = false local i = table.find(s.list, c) if i then table.remove(s.list, i) end end return c end
	s.Once = s.Connect
	function s:Fire(...) for _, c in table.clone(self.list) do if c.Connected then local ok, err = pcall(c.fn, ...) if not ok then print("ERROR " .. tostring(err)) end end end end
	function s:Wait() local co = coroutine.running() local c c = self:Connect(function(...) c:Disconnect() go(co, ...) end) return coroutine.yield() end
	return s
end
-- ---------------------------------------------------------------- Instances
local I, IM = {}, {}
local DEFAULT = { Transparency = 0, Material = "Plastic", Anchored = false }
local LIMB = nil -- set by sim: function(part) -> CFrame of a body part right now
local function inst(class) return setmetatable({ ClassName = class, _p = { Name = class }, _c = {}, _a = {} }, I) end
I.__index = function(t, k)
	local m = IM[k]
	if m then return m end
	if k == "Parent" then return rawget(t, "_parent") end
	if k == "CFrame" then
		if rawget(t, "_limb") then return LIMB(t._limb) end
		local w = rawget(t, "_weld")
		if w and w._p.Part0 and rawget(w, "_parent") then return w._p.Part0.CFrame * (w._p.C0 or CFrame.new()) * (w._p.C1 or CFrame.new()):Inverse() end
		return t._p.CFrame or CFrame.new()
	end
	if k == "Position" then return t.CFrame.Position end
	if k == "PrimaryPart" then return t._p.PrimaryPart end
	local v = t._p[k]
	if v ~= nil then return v end
	for _, c in t._c do if c._p.Name == k then return c end end
	return DEFAULT[k]
end
I.__newindex = function(t, k, v)
	if k == "Parent" then
		local old = rawget(t, "_parent")
		if old then local i = table.find(old._c, t) if i then table.remove(old._c, i) end end
		rawset(t, "_parent", v)
		if v then table.insert(v._c, t) end
	elseif k == "Position" then t._p.CFrame = t.CFrame.Rotation + v
	elseif k == "Part1" then t._p.Part1 = v rawset(v, "_weld", t)
	else t._p[k] = v end
end
function IM:FindFirstChild(n) for _, c in self._c do if c._p.Name == n then return c end end return nil end
function IM:WaitForChild(n) return self:FindFirstChild(n) end
function IM:FindFirstChildOfClass(n) for _, c in self._c do if c.ClassName == n then return c end end return nil end
function IM:GetChildren() return table.clone(self._c) end
function IM:GetDescendants() local l = {} local function f(x) for _, c in x._c do table.insert(l, c) f(c) end end f(self) return l end
function IM:IsA(c) return self.ClassName == c or (c == "BasePart" and (self.ClassName == "Part" or self.ClassName == "MeshPart")) end
function IM:Destroy() self.Parent = nil if self.ClassName == "Weld" and self._p.Part1 then rawset(self._p.Part1, "_weld", nil) end for _, c in table.clone(self._c) do c:Destroy() end end
function IM:Clone() local n = inst(self.ClassName) for k, v in self._p do n._p[k] = v end for _, c in self._c do c:Clone().Parent = n end return n end
function IM:SetAttribute(k, v) self._a[k] = v end
function IM:GetAttribute(k) return self._a[k] end
function IM:GetAttributeChangedSignal() return signal() end
function IM:GetPropertyChangedSignal() return signal() end
function IM:GetScale() return 1 end
function IM:ScaleTo() end
function IM:PivotTo(c) self._p.CFrame = c end
function IM:Play() end
function IM:Stop() end
local Instance = { new = function(class, parent) local i = inst(class) if parent then i.Parent = parent end return i end }
-- ---------------------------------------------------------------- the world: a floor at y = 0 and a wall WALL studs in front (-z)
local WALL = 70
local workspace = inst("Workspace")
workspace.Name = "Workspace"
local Terrain = inst("Terrain")
function IM:Raycast(from, dir)
	local best
	if dir[2] < -1e-6 and from[2] > 0 then local k = -from[2] / dir[2] if k <= 1 then best = { k = k, Normal = v3(0, 1, 0) } end end
	if dir[3] < -1e-6 and from[3] > -WALL then local k = (-WALL - from[3]) / dir[3] if k <= 1 and (not best or k < best.k) then best = { k = k, Normal = v3(0, 0, 1) } end end
	if not best then return nil end
	return { Position = from + dir * best.k, Normal = best.Normal, Distance = dir.Magnitude * best.k, Instance = Terrain, Material = "Slate" }
end
function IM:Spherecast(from, _, dir) return self:Raycast(from, dir) end
function IM:BulkMoveTo(parts, frames) for i, p in parts do p._p.CFrame = frames[i] end end
function IM:GetServerTimeNow() return NOW end
function IM:GetPartBoundsInRadius() return {} end
local cam = inst("Camera")
cam.CFrame, cam.FieldOfView = CFrame.lookAt(v3(16, 8, 4), v3(0, 3, -10)), 70
rawset(workspace, "CurrentCamera", cam)
local Run = inst("RunService")
for _, n in { "RenderStepped", "Heartbeat", "PreAnimation", "Stepped", "PreRender", "PostSimulation" } do rawset(Run, n, signal()) end
function IM:IsStudio() return true end
function IM:IsClient() return true end
function IM:BindToRenderStep() end
function IM:UnbindFromRenderStep() end
local PlayersS = inst("Players")
rawset(PlayersS, "PlayerAdded", signal())
local me = inst("Player")
me.Name = "Me"
rawset(me, "CharacterAdded", signal())
rawset(PlayersS, "LocalPlayer", me)
function IM:GetPlayers() return { me } end
local SERVICES = { Workspace = workspace, RunService = Run, Players = PlayersS }
local game = inst("DataModel")
function IM:GetService(n) SERVICES[n] = SERVICES[n] or inst(n) return SERVICES[n] end
function IM:Create() return { Play = function() end, Completed = signal(), Cancel = function() end } end
function IM:AddItem() end
rawset(SERVICES, "ReplicatedStorage", inst("ReplicatedStorage"))
local Shared = inst("Folder")
Shared.Name, Shared.Parent = "Shared", SERVICES.ReplicatedStorage
local warn = function(...) print("WARN " .. table.concat({ tostring((...)) }, " ")) end
local MODS, LOADED = {}, {}
local function require(m)
	local n = rawtype(m) == "string" and m or m.Name
	if LOADED[n] == nil then
		local s = Shared:FindFirstChild(n) or error("no module " .. n)
		LOADED[n] = MODS[n](s, require) or true
	end
	return LOADED[n]
end
local function module(name, fn) MODS[name] = fn local m = inst("ModuleScript") m.Name = name m.Parent = Shared end
local FRAME = 0
local function frame(dt) -- one step of the world
	NOW += dt
	FRAME += 1
	for i = #threads, 1, -1 do local t = threads[i] if t.at <= NOW + 1e-6 then table.remove(threads, i) go(t.co, table.unpack(t.a)) end end
	Run.PreAnimation:Fire(dt)
	Run.RenderStepped:Fire(dt)
	Run.Heartbeat:Fire(dt)
end
local function snapshot(name)
	table.insert(OUT, "S " .. name .. string.format(" %.3f", NOW))
	local c = cam.CFrame
	for _, p in workspace:GetDescendants() do
		if p.ClassName == "Part" then
			local tr, m, s = p.Transparency, p.CFrame, p._p.Size
			if s and tr < 0.98 and m[2] < 200 and m[2] > -50 then
				local col = p._p.Color or Color3.new(0.7, 0.7, 0.7)
				local n = {}
				for i = 1, 12 do n[i] = string.format("%.3f", m[i]) end
				table.insert(OUT, string.format("P %s %.3f %.3f %.3f %.3f %.3f %.3f %.2f %d", table.concat(n, " "), s[1], s[2], s[3], col[1], col[2], col[3], tr, p.Material == "Neon" and 1 or 0))
			end
		end
	end
end
