local MODE = nil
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
	return P, Rope.Beside(a.held:Lerp(b.held, u), P["Right Arm"], 41, 56, 0.4), a.lips:Lerp(b.lips, u), a.inward:Lerp(b.inward, u).Unit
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

-- he gives it back (KxStowStaff): out of the guard, the creature snaps the end out of the air, three gulps
local function stowed(fps, uneven)
	local ev = CLIPS.KxStowStaff.ev
	local c = body()
	local rope, clock, last = nil, num(0, 1 / fps), nil
	local sum, fast, prev, far_ = {}, 0, nil, 0
	while clock < ev.gone do
		local dt = last and math.clamp(clock - last, 1 / 240, 1 / 15) or 1 / 60
		last = clock
		local t = clock
		local P, held, lips, inward = at("KxStowStaff", t)
		for k, q in P do c.parts[k].CFrame = q end
		local h = held.Position
		local far = (h - lips).Magnitude
		local a = Rope.Nodes(0.6, 0.84)
		if not rope then rope = Rope.New(c, guard(P, held)) end
		local whole = t < ev.back
		local all = a[5]
		local out = all
		if not whole then
			local one, two = a[1] + 0.84 * 0.55, a[3] + 0.84 * 0.5
			if t < ev.gulp1 then out = math.max(all + (two - all) * smooth((t - ev.back - 0.1) / (ev.gulp1 - ev.back - 0.16)), far)
			elseif t < ev.gulp2 then out = math.max(two + (one - two) * smooth((t - ev.gulp1) / (ev.gulp2 - ev.gulp1 - 0.08)), far)
			else out = math.max(one * (1 - smooth((t - ev.gulp2) / (ev.gone - ev.gulp2))), far * (1 - smooth((t - ev.gone + 0.1) / 0.1))) end
		end
		local x = rope:Step(dt, { h = h, m = lips, inward = inward, out = out, g = 0.6, span = 0.84, s = 1, floor = 0.2, first = held.UpVector, tight = 1 - smooth((t - ev.back) / 0.15),
			snatch = whole and smooth((t - ev.back + 0.33) / 0.2) or nil })
		local worst = {}
		for _, r in { 2, 4 } do
			local s0 = a[r]
			local long = math.min(out - s0, ROD)
			if long > 0.05 then
				local e = a[r + 1] <= out and x[r + 1] or lips
				depth(P, x[r], x[r] + (e - x[r]).Unit * long, worst, r / 2 + 1)
			end
		end
		for k, w in worst do table.insert(sum, { t = t, part = k, d = w[1], rod = w[2] }) end
		if prev then for i = 2, 5 do if a[i] <= out then fast = math.max(fast, (x[i] - prev[i]).Magnitude / dt) end end end
		prev = { table.unpack(x) }
		clock += math.max(1 / fps * (1 + num(-uneven, uneven)), 1 / 400)
	end
	return sum, fast
end
local by, fast = {}, 0
for i = 1, 60 do
	math.randomseed(900 + i)
	local fps = ({ 60, 60, 60, 30, 144 })[i % 5 + 1]
	local sum, f = stowed(fps, i % 2 == 0 and 0.25 or 0.05)
	fast = math.max(fast, f)
	local seen = {}
	for _, w in sum do
		local e = by[w.part] or { most = 0, runs = 0, pictures = 0 }
		by[w.part] = e
		if w.d > 0.1 then e.pictures += 60 / fps if not seen[w.part] then seen[w.part] = true e.runs += 1 end end
		if w.d > e.most then e.most, e.t, e.rod = w.d, w.t, w.rod end
	end
end
print(string.format("put away, 60 times, fastest %.0f", fast))
for k, e in by do print(string.format("   %-10s deepest %.2f (rod %d at %.2f)   deeper than 0.1 in %d, %.1f pictures each", k, e.most, e.rod, e.t, e.runs, e.runs > 0 and e.pictures / e.runs or 0)) end
