-- StarterPlayerScripts/KaiClient (LocalScript) - 2026-12-22
-- Sukuna's Dismantle and Cleave on every screen: the server's KaiFx events -> his Blender clips (Shared.SukunaClips) + Shared.KaiFX.
-- Also starts Shared.Ragdoll's client side (bodies that are only physics for a while). Server side: Services.KaiService.
-- A script of its own so that MoveController and SukunaFX stay as they are while Flame Arrow is being worked on.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Remotes = require(Shared:WaitForChild("Remotes"))
local Rig = require(Shared:WaitForChild("RigAnimator"))
local Clips = require(Shared:WaitForChild("SukunaClips"))
local SFX = require(Shared:WaitForChild("SFX"))
local Kai = require(Shared:WaitForChild("KaiData"))
local KaiFX = require(Shared:WaitForChild("KaiFX"))
require(Shared:WaitForChild("Ragdoll")).Watch()
require(Shared:WaitForChild("FugaForge")).Start() -- Flame Arrow: the new wind-up

-- the hotbar draws its cooldown ring from ClassData
for _, move in require(Shared:WaitForChild("ClassData")).BossKits.Sukuna.Moves do
	if Kai[move.Id] and Kai[move.Id].Cooldown then move.Cooldown = Kai[move.Id].Cooldown end
end

local casts = setmetatable({}, { __mode = "k" }) -- [character] = { stop = the freestyle's stop function, loop = the cleave sound }
local function of(c)
	casts[c] = casts[c] or {}
	return casts[c]
end
local function play(c, clip, t0)
	local anim = Rig.For(c)
	local late = t0 and math.max(0, Workspace:GetServerTimeNow() - t0) or 0
	if anim and late < clip.length then anim:Play(clip, { time = late }) end
end
local function stop(c, cancelled)
	local k = of(c)
	if k.stop then k.stop(cancelled) end
	k.stop = nil
end

local ON = {
	Cast = function(c, d)
		stop(c, true)
		play(c, Clips.Dismantle, d.t0)
		of(c).stop = KaiFX.Cast(c, d)
	end,
	Cut = function(_, d) (d.great and KaiFX.Great or KaiFX.Fly)(d) end,
	Hit = function(_, d) KaiFX.Hit(d, d.scale or 1) end,
	Dash = function(c, d)
		stop(c, true)
		play(c, Clips.Lunge, d.t0)
		KaiFX.Dash(c, d)
	end,
	Grab = function(c, d)
		play(c, Clips.Cleave, d.t0)
		KaiFX.Grab(c, d)
		of(c).loop = SFX.Play("sukuna_grab", d.victim and d.victim:FindFirstChild("HumanoidRootPart"), 1, 1)
	end,
	Slice = function(c, d)
		KaiFX.Slice(c, d)
		if d.i == 1 then of(c).loop = SFX.Play("cleave_loop", d.victim and d.victim:FindFirstChild("HumanoidRootPart") or d.pos, 0.9, 1) end -- one sound for the whole flurry
	end,
	Toss = function(c, d) KaiFX.Toss(c, d) end,
	Cancel = function(c)
		stop(c, true)
		KaiFX.Drop(c)
		local k, anim = of(c), Rig.For(c)
		if k.loop and k.loop.Parent then k.loop:Stop() end
		if anim and anim.action then
			for _, n in { "Dismantle", "Lunge", "Cleave" } do
				if anim.action.clip == Clips[n] then anim:Stop(0.12) end
			end
		end
	end,
}
Remotes.Get("KaiFx").OnClientEvent:Connect(function(kind, c, d)
	if not ON[kind] or typeof(c) ~= "Instance" or not c.Parent then return end
	local ok, err = pcall(ON[kind], c, d or {})
	if not ok then warn("[KaiFX] " .. kind .. ": " .. tostring(err)) end
end)

-- he left, died or changed body: nothing of his keeps running
local function leave(c) if casts[c] then stop(c, true) KaiFX.Drop(c) casts[c] = nil end end
local function hook(p) p.CharacterRemoving:Connect(leave) end
for _, p in Players:GetPlayers() do hook(p) end
Players.PlayerAdded:Connect(hook)
