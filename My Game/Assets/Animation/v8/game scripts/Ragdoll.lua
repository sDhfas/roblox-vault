-- ReplicatedStorage/Shared/Ragdoll (ModuleScript) - 2026-12-22
-- A body that is only physics for a while: limp, its limbs hang on ball joints, it tumbles, bounces off the floor and the walls, then
-- picks itself up (Blender clip Shared.GetUpClip). Any R6 character, player or NPC. First used by the toss of Sukuna's Cleave.
--   server  Ragdoll.Start(model, o) -> true if it started. o = { time, cf, pose, velocity, spin, ignore, anchored, lead }
--             cf = where the torso is at that moment, pose = the clip pose the limbs start in (leave out: hanging straight),
--             velocity / spin = the throw (studs / s, radians / s, world), ignore = a model the body passes through (the thrower),
--             anchored = he is an anchored dummy: anchor him again once he stands, lead = the screens show him this many seconds later
--           Ragdoll.Is(model)   Ragdoll.Stop(model) (gets up now)   Ragdoll.Rise = how long getting up takes
--   client  Ragdoll.Watch() once. Nobody animates him while he is down; then the get-up starts from however he really lies.
--           Ragdoll.InHand[model] = function() -> frame of his torso, or nil. As long as it returns a frame, that is where he is drawn.
-- The server simulates the body and sends where every part is, with the time (RagdollMove, 45 x a second). The screens play that back a
-- moment later at its real speed: Roblox's own updates of a flying body start 0.2 s late and come in uneven steps. Everyone sees the same
-- tumble and nobody can fly away with it. The caller decides about stuns.

local CollectionService = game:GetService("CollectionService")
local PhysicsService = game:GetService("PhysicsService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local Ragdoll = { Rise = 0.62 }
local TAG, GROUP = "Ragdoll", "Ragdoll"
local V = Vector3.new
local up = Vector3.yAxis
local rad, deg = math.rad, math.deg

-- limb, the joint that holds it while he stands, where it hangs (in the torso / in the limb, studs at scale 1), where it points when
-- nothing pulls on it, how far it can swing from there, how far it can twist (degrees), its name in a clip
local SOCKETS = {
	{ "Head", "Neck", V(0, 1, 0), V(0, -0.5, 0), V(0, 1, -0.12), 40, 35, "neck" },
	{ "Right Arm", "Right Shoulder", V(1, 0.5, 0), V(-0.5, 0.5, 0), V(0.62, -0.7, -0.35), 92, 60, "rarm" },
	{ "Left Arm", "Left Shoulder", V(-1, 0.5, 0), V(0.5, 0.5, 0), V(-0.62, -0.7, -0.35), 92, 60, "larm" },
	{ "Right Leg", "Right Hip", V(0.5, -1, 0), V(0, 1, 0), V(0.12, -0.95, -0.3), 60, 30, "rleg" },
	{ "Left Leg", "Left Hip", V(-0.5, -1, 0), V(0, 1, 0), V(-0.12, -0.95, -0.3), 60, 30, "lleg" },
}
local ORDER = { "HumanoidRootPart", "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" } -- (how RagdollMove lists them)
local RATE = 1 / 45
local SKIN = PhysicalProperties.new(0.7, 0.5, 0.22, 1, 1)

local function angles(v) return CFrame.Angles(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end

-- ============================================================ server
local active, rising = {}, {} -- [model] = rag
local wire -- UnreliableRemoteEvent: (model, server time, frames in ORDER)

function Ragdoll.Is(model) return active[model] ~= nil or rising[model] ~= nil end

-- a ball joint between torso and limb. Its cone opens around the resting direction, so elbows never go through the ribs
local function socket(rag, S, limb)
	local s, head = rag.s, S[1] == "Head"
	local along = head and up or -up
	local limbFrame = CFrame.fromMatrix(S[4] * s, along, Vector3.xAxis)
	local dir = S[5].Unit
	local axis = along:Cross(dir)
	local rest = axis.Magnitude > 1e-3 and CFrame.fromAxisAngle(axis.Unit, math.acos(math.clamp(along:Dot(dir), -1, 1))) or CFrame.identity
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Name, a1.Name = "RagdollSocket", "RagdollSocket"
	a0.CFrame = CFrame.new(S[3] * s) * rest * limbFrame.Rotation
	a1.CFrame = limbFrame
	a0.Parent, a1.Parent = rag.torso, limb
	local ball = Instance.new("BallSocketConstraint")
	ball.Name = "RagdollJoint"
	ball.Attachment0, ball.Attachment1 = a0, a1
	ball.LimitsEnabled, ball.UpperAngle = true, S[6]
	ball.TwistLimitsEnabled, ball.TwistLowerAngle, ball.TwistUpperAngle = true, -S[7], S[7]
	ball.Restitution = 0.1
	ball.MaxFrictionTorque = 9 * s ^ 4 -- a body, not a string of sausages
	ball.Parent = rag.torso
	table.insert(rag.made, ball)
	table.insert(rag.made, a0)
	table.insert(rag.made, a1)
end

-- arms and legs of an R6 body never touch anything by themselves: each gets an invisible solid copy
local function solid(rag, limb)
	local p = Instance.new("Part")
	p.Name = "RagdollBody"
	p.Size = limb.Size * V(0.84, 0.94, 0.84)
	p.Transparency = 1
	p.CanQuery, p.CanTouch, p.CastShadow, p.Massless = false, false, false, true
	p.CollisionGroup = GROUP
	p.CustomPhysicalProperties = SKIN
	p.CFrame = limb.CFrame
	local w = Instance.new("Weld")
	w.Part0, w.Part1 = limb, p
	w.Parent = p
	p.Parent = limb
	table.insert(rag.made, p)
	return p
end

local rise
function Ragdoll.Start(model, o)
	local hum = model:FindFirstChildOfClass("Humanoid")
	local root, torso = model:FindFirstChild("HumanoidRootPart"), model:FindFirstChild("Torso")
	if active[model] or not hum or not root or not torso or hum.RigType ~= Enum.HumanoidRigType.R6 then return false end
	local was = rising[model] -- knocked down again while he was getting up
	if was then was.done() end
	local s = model:GetScale()
	local rag = { hum = hum, root = root, torso = torso, s = s, made = {}, motors = {}, groups = {}, neck = hum.RequiresNeck, breaks = hum.BreakJointsOnDeath, anchored = o.anchored == true }
	active[model] = rag
	hum.RequiresNeck, hum.BreakJointsOnDeath = false, false
	hum.PlatformStand = true
	local cf = o.cf or torso.CFrame
	root.Anchored = true
	root.CFrame = cf
	local lean = o.pose and o.pose.root and angles(o.pose.root) or CFrame.identity
	local bodies, limbs = { torso }, {}
	for _, S in SOCKETS do
		local limb, motor = model:FindFirstChild(S[1]), torso:FindFirstChild(S[2])
		if limb and motor and motor:IsA("Motor6D") then
			table.insert(rag.motors, motor)
			motor.Enabled = false
			-- the pose the clip left him in (Shared.RigAnimator does the same sum; legs are drawn relative to the upright body)
			local p = o.pose and o.pose[S[8]]
			local turn = p and angles(p) or CFrame.identity
			if p and (S[8] == "rleg" or S[8] == "lleg") then turn = lean:Inverse() * turn end
			limb.CFrame = cf * CFrame.new(motor.C0.Position + (p and p.p or Vector3.zero) * s) * turn * CFrame.new(motor.C1.Position):Inverse()
			socket(rag, S, limb)
			table.insert(limbs, limb)
			table.insert(bodies, S[1] == "Head" and limb or solid(rag, limb))
		end
	end
	for _, p in { torso, model:FindFirstChild("Head") } do -- his own parts pass through each other
		rag.groups[p] = p.CollisionGroup
		p.CollisionGroup = GROUP
	end
	if o.ignore then
		for _, n in { "Torso", "Head", "HumanoidRootPart" } do
			local q = o.ignore:FindFirstChild(n)
			for _, p in q and bodies or {} do
				local no = Instance.new("NoCollisionConstraint")
				no.Part0, no.Part1 = p, q
				no.Parent = torso
				table.insert(rag.made, no)
			end
		end
	end
	model:SetAttribute("RagdollLead", o.lead or 0.12)
	CollectionService:AddTag(model, TAG)
	root.Anchored = false
	local v, spin = o.velocity or Vector3.zero, o.spin or Vector3.zero
	table.insert(limbs, root)
	for _, p in limbs do
		if p:CanSetNetworkOwnership() then p:SetNetworkOwner(nil) end
		p.AssemblyLinearVelocity = v + spin:Cross(p.Position - cf.Position)
		p.AssemblyAngularVelocity = spin
	end
	local born, sent = os.clock(), -1
	rag.feed = RunService.PostSimulation:Connect(function()
		local t = os.clock()
		if not root.Parent or t - born > (o.time or 1.3) + 3 then rag.feed:Disconnect() return end
		if t - sent < RATE then return end
		sent = t
		local frames = {}
		for i, n in ORDER do
			local p = model:FindFirstChild(n)
			frames[i] = p and p.CFrame or cf
		end
		wire:FireAllClients(model, Workspace:GetServerTimeNow(), frames)
	end)
	wire:FireAllClients(model, Workspace:GetServerTimeNow(), (function()
		local first = {}
		for i, n in ORDER do first[i] = model:FindFirstChild(n) and model[n].CFrame or cf end
		return first
	end)())
	task.delay(o.time or 1.3, rise, model, rag)
	return true
end

-- room to stand: straight up from the floor under him, a step away from any wall he lies against
local function standing(model, rag)
	local s, at, look = rag.s, rag.torso.Position, rag.torso.CFrame
	local rp = RaycastParams.new()
	local skip = { model }
	for _, p in Players:GetPlayers() do if p.Character then table.insert(skip, p.Character) end end
	rp.FilterDescendantsInstances = skip
	rp.RespectCanCollide = true
	local hit = Workspace:Raycast(at + up * 1.2 * s, -up * 9 * s, rp)
	if not hit then return nil end
	local p = hit.Position + up * 3 * s
	for i = 0, 7 do
		local d = V(math.cos(i * math.pi / 4), 0, math.sin(i * math.pi / 4))
		local wall = Workspace:Raycast(p, d * 1.35 * s, rp)
		if wall then p -= d * (1.35 * s - wall.Distance) end
	end
	local face = look.UpVector * V(1, 0, 1) -- he comes up looking where his head points
	if face.Magnitude < 0.3 then face = look.LookVector * V(1, 0, 1) end
	if face.Magnitude < 0.05 then face = -Vector3.zAxis end
	return CFrame.lookAt(p, p + face)
end

function rise(model, rag)
	if active[model] ~= rag then return end
	if not model.Parent then
		active[model] = nil
		return
	end
	if rag.hum.Health <= 0 then return end -- he stays down for good
	active[model] = nil
	rag.feed:Disconnect()
	local stand = standing(model, rag)
	for _, m in rag.made do m:Destroy() end
	for p, g in rag.groups do if p.Parent then p.CollisionGroup = g end end
	local root, hum = rag.root, rag.hum
	root.Anchored = true
	for _, m in rag.motors do m.Enabled = true end
	root.CFrame = stand or CFrame.new(rag.torso.Position)
	root.AssemblyLinearVelocity, root.AssemblyAngularVelocity = Vector3.zero, Vector3.zero -- (an anchored part keeps its speed: he would run on the spot)
	hum.PlatformStand = false
	hum.RequiresNeck, hum.BreakJointsOnDeath = rag.neck, rag.breaks
	model:SetAttribute("RiseAt", root.CFrame)
	CollectionService:RemoveTag(model, TAG)
	rising[model] = rag
	function rag.done()
		if rising[model] ~= rag then return end
		rising[model] = nil
		if not root.Parent then return end
		root.Anchored = rag.anchored
		local owner = Players:GetPlayerFromCharacter(model)
		if owner and not rag.anchored and root:CanSetNetworkOwnership() then root:SetNetworkOwner(owner) end
	end
	task.delay(stand and Ragdoll.Rise or 0, rag.done) -- (nothing under him: he just keeps falling)
end

function Ragdoll.Stop(model)
	local rag = active[model]
	if rag then rise(model, rag) end
end

if RunService:IsServer() then
	pcall(function() PhysicsService:RegisterCollisionGroup(GROUP) end)
	PhysicsService:CollisionGroupSetCollidable(GROUP, GROUP, false)
	wire = ReplicatedStorage:FindFirstChild("RagdollMove") or Instance.new("UnreliableRemoteEvent")
	wire.Name = "RagdollMove"
	wire.Parent = ReplicatedStorage
	CollectionService:GetInstanceRemovedSignal(TAG):Connect(function(model) if not model.Parent then active[model], rising[model] = nil, nil end end)
end

-- ============================================================ client
local PARTS = { neck = { "Torso", "Head", "Neck" }, rarm = { "Torso", "Right Arm", "Right Shoulder" }, larm = { "Torso", "Left Arm", "Left Shoulder" },
	rleg = { "Torso", "Right Leg", "Right Hip" }, lleg = { "Torso", "Left Leg", "Left Hip" } }

-- the pose the animator would have to hold for the body to lie exactly as it does (world = part frames) with its root standing at cf
local function readPose(model, world, cf)
	local root, torso = model:FindFirstChild("HumanoidRootPart"), model:FindFirstChild("Torso")
	local function joint(m, a, b)
		local q = m.C0.Rotation
		return q * (m.C0:Inverse() * a:ToObjectSpace(b) * m.C1) * q:Inverse()
	end
	local function value(j, turn)
		local x, y, z = (turn * j.Rotation):ToEulerAnglesXYZ()
		return { r = V(deg(x), deg(y), deg(z)), p = j.Position }
	end
	local base = joint(root.RootJoint, cf, world.Torso)
	local pose = { root = value(base, CFrame.identity) }
	for key, n in PARTS do
		local m = torso:FindFirstChild(n[3])
		if m and world[n[2]] then pose[key] = value(joint(m, world.Torso, world[n[2]]), (key == "rleg" or key == "lleg") and base.Rotation or CFrame.identity) end
	end
	return pose
end
Ragdoll.ReadPose = readPose

-- one joint value of the animator ({ r = degrees, p = studs }) as a frame
function Ragdoll.Frame(j) return CFrame.new(j.p) * CFrame.Angles(rad(j.r.X), rad(j.r.Y), rad(j.r.Z)) end

Ragdoll.InHand = {}

function Ragdoll.Watch()
	local Rig = require(script.Parent:WaitForChild("RigAnimator"))
	local GetUp = require(script.Parent:WaitForChild("GetUpClip"))
	local down, count = {}, 0
	local early = setmetatable({}, { __mode = "k" }) -- [model] = what arrived before we knew he had fallen
	local function take(model, t, frames)
		if typeof(model) ~= "Instance" then return end
		local list = down[model] and down[model].film or early[model]
		if not list or not down[model] and #list > 0 and t - list[#list].t > 1 then
			list = {}
			early[model] = list
		end
		local i = #list
		while i > 0 and list[i].t > t do i -= 1 end -- (they can arrive out of order)
		table.insert(list, i + 1, { t = t, f = frames })
	end
	ReplicatedStorage:WaitForChild("RagdollMove").OnClientEvent:Connect(take)

	-- where every part is at server time t: { frames in ORDER }
	local function film(list, t)
		local n = #list
		if t <= list[1].t then return list[1].f end
		for i = n - 1, 1, -1 do
			local a, b = list[i], list[i + 1]
			if t >= b.t then return b.f end
			if t >= a.t then
				local u, out = (t - a.t) / math.max(b.t - a.t, 1e-3), {}
				for k, cf in a.f do out[k] = cf:Lerp(b.f[k], u) end
				return out
			end
		end
		return list[n].f
	end
	local function step(d, dt)
		local hold = Ragdoll.InHand[d.model]
		local held, f = hold and hold(), nil
		if #d.film > 0 then
			local t = Workspace:GetServerTimeNow() - d.lead
			local newest = d.film[#d.film].t
			if t > newest and not d.lying then -- a slow connection: show him later rather than frozen in mid-air
				d.lead += t - newest
				t = newest
			end
			f = film(d.film, t)
			d.lying = t - d.film[1].t > 1.2
		end
		if held or not f then
			d.at, d.loose, d.off = held or d.at, 0, nil
		else
			Ragdoll.InHand[d.model] = nil
			-- how far the hand was from where the body starts to fly: gone within a few frames
			d.off = d.off or { d.at.Position - f[1].Position, d.at.Rotation * f[1].Rotation:Inverse() }
			d.loose = math.min(1, d.loose + dt / 0.12)
			local k = (1 - d.loose) ^ 2
			d.at = CFrame.identity:Lerp(d.off[2], k) * f[1].Rotation + f[1].Position + d.off[1] * k
		end
		d.world = { Torso = d.at }
		for i, n in ORDER do
			local p = d.parts[n]
			if p and p.Parent then
				d.world[n] = i == 1 and d.at or d.at * (f and d.rel[n]:Lerp(f[1]:ToObjectSpace(f[i]), d.loose) or d.rel[n])
				p.CFrame = d.world[n]
			end
		end
	end
	local function fall(model)
		if down[model] or not model:IsDescendantOf(Workspace) then return end
		local a, torso, root = Rig.For(model), model:FindFirstChild("Torso"), model:FindFirstChild("HumanoidRootPart")
		if not a or not torso or not root then return end
		local film = {}
		for _, q in early[model] or {} do if Workspace:GetServerTimeNow() - q.t < 1 then table.insert(film, q) end end -- (nothing left over from his last fall)
		-- how his limbs are at this moment (the animator knows; the parts themselves have already come loose)
		local d = { model = model, parts = { HumanoidRootPart = root }, rel = {}, film = film, lead = model:GetAttribute("RagdollLead") or 0.12, loose = 0, at = root.CFrame }
		early[model] = nil
		local lean = Ragdoll.Frame(a.last.root).Rotation
		for key, n in PARTS do
			local p, m = model:FindFirstChild(n[2]), torso:FindFirstChild(n[3])
			if p and m then
				local j = Ragdoll.Frame(a.last[key])
				if key == "rleg" or key == "lleg" then j = CFrame.new(j.Position) * lean:Inverse() * j.Rotation end
				d.parts[n[2]], d.rel[n[2]] = p, CFrame.new(m.C0.Position) * j * CFrame.new(m.C1.Position):Inverse()
			end
		end
		Rig.Suspend(model, true)
		for _, j in a.joints do j.motor.Transform = CFrame.identity end
		for _, p in d.parts do -- (on this screen only: we move him ourselves)
			p.Anchored = true
			p.AssemblyLinearVelocity, p.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
		end
		down[model] = d
		count += 1
		if count == 1 then
			RunService:BindToRenderStep("Ragdoll", Enum.RenderPriority.Camera.Value - 2, function(dt)
				for _, q in down do step(q, dt) end
			end)
		end
	end
	local function stand(model)
		local d = down[model]
		if not d then return end
		down[model], Ragdoll.InHand[model] = nil, nil
		count -= 1
		if count == 0 then RunService:UnbindFromRenderStep("Ragdoll") end
		for n, p in d.parts do if n ~= "HumanoidRootPart" and p.Parent then p.Anchored = false end end
		Rig.Suspend(model, false)
		local a, cf, root = model.Parent and Rig.For(model), model:GetAttribute("RiseAt"), d.parts.HumanoidRootPart
		if not a or not cf or not root.Parent or not d.world then return end
		root.CFrame = cf
		root.AssemblyLinearVelocity, root.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
		for key, v in readPose(model, d.world, cf) do a.last[key] = v end
		a:Play(GetUp)
		if model == (Players.LocalPlayer and Players.LocalPlayer.Character) then -- his own camera comes up with him
			local hum = a.humanoid
			local head = V(0, 1.5, 0) -- (the point above the root that Roblox's camera looks at)
			hum.CameraOffset = cf:PointToObjectSpace(d.world.Torso * head) - head
			TweenService:Create(hum, TweenInfo.new(0.55, Enum.EasingStyle.Sine), { CameraOffset = Vector3.zero }):Play()
		end
	end
	CollectionService:GetInstanceAddedSignal(TAG):Connect(fall)
	CollectionService:GetInstanceRemovedSignal(TAG):Connect(stand)
	for _, model in CollectionService:GetTagged(TAG) do fall(model) end
end

return Ragdoll
