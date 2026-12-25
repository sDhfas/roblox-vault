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
			boxes = boxes or Rope.Boxes(c, true)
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
local function trial(label, swing, n)
	math.randomseed(11)
	local by, bad = {}, 0
	local speed, when = 0, 0
	local slow = {}
	for i = 1, n do
		local fps = ({ 60, 60, 60, 30, 144 })[i % 5 + 1]
		local sum, film = run(fps, i % 2 == 0 and 0.25 or 0.05, swing)
		local seen = {}
		for _, w in sum do
			local e = by[w.part] or { most = 0, runs = 0, pictures = 0 }
			by[w.part] = e
			if w.d > 0.1 then
				e.pictures += 60 / fps
				if not seen[w.part] then seen[w.part] = true e.runs += 1 end
			end
			if w.d > e.most then e.most, e.t, e.rod = w.d, w.t, w.rod end
		end
		local m = 0
		for _, f in film do if f.fast > m then m = f.fast if m > speed then speed, when = m, f.t end end end
		table.insert(slow, m)
	end
	print(label .. " (" .. n .. " draws)   fastest end of a rod " .. string.format("%.0f studs/s at %.2f", speed, when))
	for k, e in by do print(string.format("   %-10s deepest %.2f (rod %d at %.2f)   deeper than 0.1 in %d of %d draws, %.1f pictures each", k, e.most, e.rod, e.t, e.runs, n, e.runs > 0 and e.pictures / e.runs or 0)) end
end
-- ------------------------------------------------------------ as it is in the game now (night51)
local function old(rope, dt, q, b)
	local x = rope:Step(dt, q)
	if not b.whole then return x end
	local u = smooth((b.after - CATCH) / HAVE)
	if u <= 0 then return x end
	local to = b.guard(b.P, b.held)
	local round = V(0, 0, -1) * (1.5 * math.sin(math.pi * u))
	local mixed = {}
	for i = 1, 5 do mixed[i] = x[i]:Lerp(to[i], u) + round * (i == 1 and 0 or i == 2 and 0.5 or 1) end
	return (Rope.Clear(b.boxes, mixed, { s = 1, span = q.span, held = u * u * u }))
end

-- ------------------------------------------------------------ the wrist flicks them round to his front, they swing up in front of his other hand, the hand takes the last one out of the air
local function new(P)
	return function(rope, dt, q, b)
		local look = V(0, 0, -1)
		if b.whole then
			q.wall = { cf = b.root, x = P.wx, z = P.wz }
			if b.after < P.till then q.flick = look * P.flick + V(P.side or 0, P.up or 0, 0) end
		end
		local x = rope:Step(dt, q)
		if not b.whole then return x end
		local v = smooth((b.after - P.from) / (CATCH - P.from))
		if v <= 0 then return x end
		local u = smooth((b.after - CATCH) / HAVE)
		local to = b.guard(b.P, b.held)
		local mixed = {}
		for i = 1, 5 do mixed[i] = x[i]:Lerp(to[i] + look * (P.ahead * (1 - u) * (i == 1 and 0 or i <= 3 and P.half or 1)), v) end
		return (Rope.Clear(b.boxes, mixed, { s = 1, span = q.span, held = v * v * v, wall = q.wall }))
	end
end

-- one draw as numbers for film.py
math.randomseed(SEED or 3)
for i = 1, (SEED or 3) do num(0, 1) end
local pick = WHICH == "old" and old or new({ wx = 1, wz = 0.5, flick = 150, till = 0.4, from = 0.3, ahead = 1.3, half = 0.5 })
local _, film = run(60, 0.02, pick)
for _, f in film do
	local l = { string.format("%.4f", f.t) }
	for i = 1, 5 do table.insert(l, string.format("%.3f %.3f %.3f", f.x[i].X, f.x[i].Y, f.x[i].Z)) end
	print(table.concat(l, " "))
end
