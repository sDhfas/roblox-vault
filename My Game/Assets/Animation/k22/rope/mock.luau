-- just enough of Roblox's Vector3 and CFrame for Shared.KuroRope
local V3 = {}
local Vector3 = {}
local function new(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, V3) end
Vector3.new = new
Vector3.zero, Vector3.one, Vector3.xAxis, Vector3.yAxis, Vector3.zAxis = new(0, 0, 0), new(1, 1, 1), new(1, 0, 0), new(0, 1, 0), new(0, 0, 1)
local M = {}
function V3.__index(v, k)
	if k == "Magnitude" then return math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z) end
	if k == "Unit" then local m = v.Magnitude return new(v.X / m, v.Y / m, v.Z / m) end
	return M[k]
end
function V3.__add(a, b) return new(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
function V3.__sub(a, b) return new(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
function V3.__unm(a) return new(-a.X, -a.Y, -a.Z) end
function V3.__mul(a, b)
	if type(a) == "number" then return new(a * b.X, a * b.Y, a * b.Z) end
	if type(b) == "number" then return new(a.X * b, a.Y * b, a.Z * b) end
	return new(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
function V3.__div(a, b) return new(a.X / b, a.Y / b, a.Z / b) end
function V3.__eq(a, b) return a.X == b.X and a.Y == b.Y and a.Z == b.Z end
function M.Dot(a, b) return a.X * b.X + a.Y * b.Y + a.Z * b.Z end
function M.Cross(a, b) return new(a.Y * b.Z - a.Z * b.Y, a.Z * b.X - a.X * b.Z, a.X * b.Y - a.Y * b.X) end
function M.Lerp(a, b, t) return new(a.X + (b.X - a.X) * t, a.Y + (b.Y - a.Y) * t, a.Z + (b.Z - a.Z) * t) end
local C = {}
local CFrame = {}
-- p, right, up, back (the three columns)
local function cf(p, r, u, b) return setmetatable({ Position = p, XVector = r, YVector = u, ZVector = b, RightVector = r, UpVector = u, LookVector = -b }, C) end
CFrame.of = cf
function CFrame.fromMatrix(p, x, y, z) return cf(p, x, y, z) end
function CFrame.new(x, y, z, a, b, c, d, e, f, g, h, i)
	if type(x) ~= "number" then return cf(x or Vector3.zero, Vector3.xAxis, Vector3.yAxis, Vector3.zAxis) end
	if not a then return cf(new(x, y, z), Vector3.xAxis, Vector3.yAxis, Vector3.zAxis) end
	return cf(new(x, y, z), new(a, d, g), new(b, e, h), new(c, f, i))
end
C.__index = {
	PointToObjectSpace = function(q, v) local d = v - q.Position return new(d:Dot(q.XVector), d:Dot(q.YVector), d:Dot(q.ZVector)) end,
	VectorToObjectSpace = function(q, d) return new(d:Dot(q.XVector), d:Dot(q.YVector), d:Dot(q.ZVector)) end,
	VectorToWorldSpace = function(q, v) return q.XVector * v.X + q.YVector * v.Y + q.ZVector * v.Z end,
	Lerp = function(a, b, t)
		local x, y = a.XVector:Lerp(b.XVector, t).Unit, a.YVector:Lerp(b.YVector, t)
		y = (y - x * y:Dot(x)).Unit
		return cf(a.Position:Lerp(b.Position, t), x, y, x:Cross(y))
	end,
}
function C.__mul(a, b)
	if getmetatable(b) == V3 then return a.Position + a:VectorToWorldSpace(b) end
	return cf(a * b.Position, a:VectorToWorldSpace(b.XVector), a:VectorToWorldSpace(b.YVector), a:VectorToWorldSpace(b.ZVector))
end
