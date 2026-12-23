-- StarterPlayerScripts/NightTestClient (LocalScript) - TEST ONLY, partner of ServerScriptService/NightTest. Sleeps unless that test runs.
local RS = game:GetService("ReplicatedStorage")
local ev = RS:WaitForChild("NightTest", 15)
if not ev then return end
local Players, WS = game:GetService("Players"), game:GetService("Workspace")
local STS = game:GetService("StudioTestService")
local me = Players.LocalPlayer
local E = RS:WaitForChild("RemoteEvents")
local errors = {}
game:GetService("LogService").MessageOut:Connect(function(m, kind)
	if (kind == Enum.MessageType.MessageError or kind == Enum.MessageType.MessageWarning) and #errors < 12 then table.insert(errors, m:sub(1, 240)) end
end)
local DO = {}
function DO.ready() return me.Character ~= nil end
function DO.errors() return errors end
function DO.class(id) E.DevAction:FireServer("SetClass", id) end
function DO.m1(n, gap, aim) for i = 1, n do E.M1:FireServer(i, aim) task.wait(gap) end end
function DO.gun(n, gap, aim) for _ = 1, n do E.GunShot:FireServer("M1", aim) task.wait(gap) end end
function DO.cast(id, aim, target) E.MoveCast:FireServer(id, aim, target) end
function DO.leave() task.delay(0.2, function() if STS:CanLeaveTest() then STS:LeaveTest() end end) end
function DO.state()
	local cam = WS.CurrentCamera
	local s = { wheels = 0, fx = 0, camera = cam.CameraType.Name, black = 1, results = false }
	s.subject = cam.CameraSubject and cam.CameraSubject.Parent and cam.CameraSubject.Parent.Name
	for _, x in WS:GetChildren() do if x.Name == "SukunaWheel" then s.wheels += 1 end end
	for _, n in { "MoveFXRuntime", "SFXRuntime", "MaiGunRuntime" } do
		local f = WS:FindFirstChild(n)
		if f then for _, x in f:GetDescendants() do if x:IsA("BasePart") and x.Transparency < 1 then s.fx += 1 end end end
	end
	local gui = me:FindFirstChild("PlayerGui")
	local mt = gui and gui:FindFirstChild("MatchTransition")
	local fr = mt and mt:FindFirstChildOfClass("Frame")
	if fr then s.black = fr.BackgroundTransparency end
	for _, x in gui and gui:GetDescendants() or {} do if x.Name == "Results" and x:IsA("GuiObject") and x.Visible then s.results = true end end
	return s
end
ev.OnClientEvent:Connect(function(id, what, ...)
	local ok, r = pcall(DO[what], ...)
	if id > 0 then
		if not ok then r = "ERROR " .. tostring(r) elseif r == nil then r = true end
		ev:FireServer(id, r)
	end
end)
