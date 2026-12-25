local WHICH,SEED,N=nil,nil,nil
-- draws of the staff outside the game, many times with other frame times: what goes through him, how fast does it move
local V = Vector3.new
local ROD = 2.1
local CATCH, HAVE = 0.62, 0.26
local function smooth(x) x = math.clamp(x, 0, 1) return x * x * (3 - 2 * x) end
local function read(row) -- -> parts, fist, held, lips, inward
	local P = {}
	local i = 1
	for _, k in { "Torso", "Head", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do
		P[k] = CFrame.new(table.unpack(row, i, i + 11))
		i += 12
	end
	local h = V(row[i], row[i + 1], row[i + 2]) i += 3
	local held = CFrame.new(h.X, h.Y, h.Z, table.unpack(row, i, i + 8)) i += 9
	local lips = V(row[i], row[i + 1], row[i + 2]) i += 3
	local inward = V(row[i], row[i + 1], row[i + 2])
	return P, held, lips, inward
end
local frames = {}
for name, c in CLIPS do
	local F = {}
	for i, row in c.f do local P, held, lips, inward = read(row) F[i] = { P = P, held = held, lips = lips, inward = inward } end
	frames[name] = F
end
local function at(name, t)
	local F = frames[name]
	local x = math.clamp(t * 60, 0, #F - 1.001)
	local i = math.floor(x)
	local a, b, u = F[i + 1], F[i + 2], x - i
	local P = {}
	for k, q in a.P do P[k] = q:Lerp(b.P[k], u) end
	return P, a.held:Lerp(b.held, u), a.lips:Lerp(b.lips, u), a.inward:Lerp(b.inward, u).Unit
end
-- a body with the parts the module asks for
local function body()
	local parts = {}
	local c = { parts = parts }
	for _, k in { "Torso", "Head", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do parts[k] = { CFrame = CFrame.new(0, 0, 0) } end
	function c:GetScale() return 1 end
	function c:FindFirstChild(n) return parts[n] end
	return c
end
local HALF = { Torso = V(1, 1, 0.5), Head = V(0.6, 0.6, 0.6), ["Left Arm"] = V(0.5, 1, 0.5), ["Right Arm"] = V(0.5, 1, 0.5), ["Left Leg"] = V(0.5, 1, 0.5), ["Right Leg"] = V(0.5, 1, 0.5) }
local function depth(P, a, b, worst, rod)
	local n = math.ceil((b - a).Magnitude / 0.15)
	for i = 0, n do
		local w = a:Lerp(b, i / n)
		for name, h in HALF do
			local q = P[name]:PointToObjectSpace(w)
			local key = name
			if q.Y < -0.42 and (name == "Right Arm" or name == "Left Arm") then key = name == "Right Arm" and "right fist" or "left fist" end
			local d = name == "Head" and math.min(0.6 - math.sqrt(q.X * q.X + q.Z * q.Z), 0.58 - math.abs(q.Y)) or math.min(h.X - math.abs(q.X), h.Y - math.abs(q.Y), h.Z - math.abs(q.Z))
			if d > 0.03 and d > (worst[key] and worst[key][1] or 0) then worst[key] = { d, rod } end
		end
	end
end
-- the shape of his guard (BUILD.Staff: w.place with w.catch = 1): five positions
local function guard(P, held, k)
	local d1 = held.UpVector
	local end1 = held.Position + d1 * 0.6
	local left = P["Left Arm"] * V(0, -0.92, 0) + V(0, 0, -0.32)
	local d3 = V(-0.05, 0.94, -0.33).Unit
	local target = left - d3 * 0.67
	local bridge = target - end1
	local d2 = bridge.Unit
	local middle = (end1 + target) * 0.5 - V(0, 0.23, 0)
	local axis = (bridge + d2 * 0.23).Unit
	return { end1, middle - axis * ROD * 0.5, middle + axis * ROD * 0.5, target, target + d3 * ROD }
end
local function length(t, ev, far, grip, span)
	local a = Rope.Nodes(grip, span)
	local all = a[5]
	if t < ev.out then
		local one, two = a[1] + span * 0.55, a[3] + span * 0.5
		if t < ev.tug1 then return far end
		if t < ev.tug2 then return math.max(one + (two - one) * smooth((t - ev.tug1) / 0.3) ^ 1.2, far) end
		return math.max(two + (all - two) * smooth((t - ev.tug2) / (ev.out - ev.tug2)) ^ 1.3, far)
	end
	return all
end
local ARG = MODE or "old"
local rng = Random and Random.new(5) or nil
local function num(a, b) return a + (b - a) * math.random() end
-- one draw. fps, how uneven the pictures come. -> list of what is wrong
local function run(fps, uneven, swing, tell)
	local ev = CLIPS.KxPullStaff.ev
	local c = body()
	local rope, clock, last = nil, num(0, 1 / fps), nil
	local boxes
	local sum, prev = {}, nil
	local film = {}
	while clock < 3.05 do
		local dt = last and math.clamp(clock - last, 1 / 240, 1 / 15) or 1 / 60
		last = clock
		local t = clock
		local P, held, lips, inward = at("KxPullStaff", t)
		for k, q in P do c.parts[k].CFrame = q end
		if t >= ev.grab then
			local h = held.Position
			local far = (h - lips).Magnitude
			local going = t < ev.out
			local g, span = 0.60, 0.84
			if going then g += math.max(1.75 - g, 0) * (1 - smooth((t - ev.grab) / 0.3)) end
			local a = Rope.Nodes(g, span)
			rope = rope or Rope.New(c)
			boxes = boxes or Rope.Boxes(c, true, true)
			local whole = not going
			local after = going and 0 or t - ev.out
			local out = whole and a[5] or length(t, ev, far, g, span)
			local x = swing(rope, dt, { h = h, m = lips, inward = inward, out = out, g = g, span = span, s = 1, floor = 0.2, first = held.UpVector, tight = going and 0 or smooth(after / 0.3) },
				{ P = P, held = held, after = after, whole = whole, boxes = boxes, guard = guard, root = CFrame.new(0, 3, 0) })
			if whole then
				local worst = {}
				depth(P, x[2], x[2] + (x[3] - x[2]).Unit * ROD, worst, 2)
				depth(P, x[4], x[4] + (x[5] - x[4]).Unit * ROD, worst, 3)
				for k, w in worst do table.insert(sum, { t = t, part = k, d = w[1], rod = w[2] }) end
				local fast = 0
				if prev then for i = 2, 5 do fast = math.max(fast, (x[i] - prev.x[i]).Magnitude / (t - prev.t)) end end
				table.insert(film, { t = t, x = { table.unpack(x) }, fast = fast })
				prev = { t = t, x = { table.unpack(x) } }
			end
		end
		clock += math.max(1 / fps * (1 + num(-uneven, uneven)), 1 / 400)
	end
	return sum, film
end

-- the rear end of the first rod, before and after Rope.Beside: in what is it, how fast does it go
for _, name in { "KxPullStaff", "KxStowStaff" } do
	local F = frames[name]
	for _, fix in { false, true } do
		local by, fast, prev, when = {}, 0, nil, 0
		for f = 1, #F do
			local q = F[f]
			local arm = q.P["Right Arm"]
			local held = fix and Rope.Beside(q.held, arm, 41, 56, 0.4) or q.held
			local e = held.Position - held.UpVector * 1.5
			local t = (f - 1) / 60
			if name == "KxPullStaff" and t > CLIPS.KxPullStaff.ev.out or name == "KxStowStaff" and t < CLIPS.KxStowStaff.ev.back then
				local w = {}
				depth(q.P, held.Position - held.UpVector * 0.55, e, w, 1)
				for k, d in w do local b = by[k] or { 0, 0, 0 } by[k] = b if d[1] > 0.1 then b[2] += 1 end if d[1] > b[1] then b[1], b[3] = d[1], t end end
				if prev and (e - prev).Magnitude * 60 > fast then fast, when = (e - prev).Magnitude * 60, t end
				prev = e
			end
		end
		local l = {}
		for k, b in by do table.insert(l, string.format("%s %.2f at %.2f (%d pictures over 0.1)", k, b[1], b[3], b[2])) end
		print(name, fix and "beside" or "as it is", string.format("fastest %.0f at %.2f", fast, when), table.concat(l, ", "))
	end
end
