-- ReplicatedStorage/NightHarness (ModuleScript) - TEST ONLY (2026-12-23), not part of the game: nothing requires it. Removed at the end of the work.
local T = {}
function T.client()
	local Players, Run, RS = game:GetService("Players"), game:GetService("RunService"), game:GetService("ReplicatedStorage")
	local p = Players.LocalPlayer
	local E = RS:WaitForChild("RemoteEvents")
	_G.AIM = Vector3.new(-30, 3, -350)
	_G.CAM = function(from, to, fov)
		local cam = workspace.CurrentCamera
		pcall(function() Run:UnbindFromRenderStep("TestCam") end)
		if not from then cam.CameraType = Enum.CameraType.Custom cam.FieldOfView = 70 return end
		Run:BindToRenderStep("TestCam", Enum.RenderPriority.Camera.Value + 5, function()
			cam.CameraType = Enum.CameraType.Scriptable
			cam.FieldOfView = fov or 70
			cam.CFrame = CFrame.lookAt(typeof(from) == "function" and from() or from, typeof(to) == "function" and to() or to)
		end)
		task.wait(0.15)
		local s = cam:WorldToViewportPoint(Vector3.new(-30, 4.3, -350))
		return string.format("dummy: moveTo %d, %d", s.X, s.Y - 58)
	end
	_G.CLEAN = function()
		for _, g in p.PlayerGui:GetChildren() do
			if g:IsA("ScreenGui") and (g.Name:find("ShrineMenu") or table.find({ "DevForceStart", "MoveHotbar", "AuraHUD", "MatchHUD", "LobbyWelcome", "MusicToggle" }, g.Name)) then g.Enabled = false end
		end
	end
	_G.SETUP = function(class, quality)
		local t = os.clock()
		while not p:GetAttribute("DataLoaded") and os.clock() - t < 20 do task.wait(0.2) end
		E.DevAction:FireServer("SetClass", class)
		task.wait(1)
		if not p:GetAttribute("DevNoCooldowns") then E.DevAction:FireServer("NoCooldowns") end
		if quality then p:SetAttribute("Graphics", quality) end
		task.wait(0.6)
		_G.CLEAN()
		return tostring(p:GetAttribute("Class")) .. " cd-off " .. tostring(p:GetAttribute("DevNoCooldowns"))
	end
	_G.RUN = function(list)
		for _, m in list do
			E.MoveCast:FireServer(m[1], _G.AIM)
			task.wait(m[2])
		end
	end
	_G.FXCOUNT = function()
		local n, names = 0, {}
		for _, c in workspace:GetChildren() do
			if c.Name:find("Runtime") or c.Name:find("FX") then
				for _, x in c:GetDescendants() do
					if x:IsA("BasePart") and x.Transparency < 1 and x.Position.Y > -400 and not x.Name:find("Garuda") then n += 1 names[x.Name] = (names[x.Name] or 0) + 1 end
				end
			end
		end
		return n, names
	end
	local ev = RS:FindFirstChild("Abuse")
	if ev then
		local bad = { 0 / 0, "x", Vector3.new(0 / 0, 0, 0), Vector3.new(1e9, 0, 0), {}, false }
		if _G.ABC then _G.ABC:Disconnect() end
		_G.ABC = ev.OnClientEvent:Connect(function(what, a, b)
			if what == "cast" then E.MoveCast:FireServer(a, _G.AIM)
			elseif what == "spam" then for _ = 1, 6 do E.MoveCast:FireServer(a, _G.AIM) task.wait(0.03) end
			elseif what == "bad" then for i = 1, 6 do E.MoveCast:FireServer(a, bad[i]) end E.MoveCast:FireServer(a)
			elseif what == "act" then E[a]:FireServer("Turn", bad[3]) E[a]:FireServer("Turn", "x") E[a]:FireServer(nil) E[a]:FireServer({}, {}) E[a]:FireServer("Release", 0 / 0)
			elseif what == "release" then E[a]:FireServer("Release", b)
			elseif what == "class" then E.DevAction:FireServer("SetClass", a)
			elseif what == "count" then
				local n, names = _G.FXCOUNT()
				local t = {}
				for k, v in names do table.insert(t, k .. "x" .. v) end
				ev:FireServer(n, table.concat(t, ","))
			end
		end)
	end
	return "client ready"
end
function T.server()
	local RS, WS, Players = game:GetService("ReplicatedStorage"), workspace, game:GetService("Players")
	local dummy = WS.Lobby.TrainingDummy.Dummy
	local hum = dummy:FindFirstChildOfClass("Humanoid")
	_G.HITS, _G.T0 = {}, os.clock()
	local last = hum.Health
	hum.HealthChanged:Connect(function(h)
		if h < last - 0.01 then table.insert(_G.HITS, string.format("%.2f:%.1f", os.clock() - _G.T0, last - h)) end
		last = h
	end)
	_G.TOLD = function() local a = table.concat(_G.HITS, " ") _G.HITS = {} return a end
	_G.HOME = function(d, x)
		local p = Players:GetPlayers()[1]
		p.Character:SetAttribute("ACGraceUntil", WS:GetServerTimeNow() + 3)
		local r = p.Character.HumanoidRootPart
		r.AssemblyLinearVelocity = Vector3.zero
		r.CFrame = CFrame.lookAt(Vector3.new(-30 + (x or 0), 4.2, -350 - (d or 26)), Vector3.new(-30, 4.2, -350))
	end
	local ev = Instance.new("RemoteEvent")
	ev.Name = "Abuse"
	ev.Parent = RS
	local reply
	ev.OnServerEvent:Connect(function(_, ...) reply = { ... } end)
	-- { Class, Act, Dist, Other, Moves = { { id, windup, damage, seconds until it is over, release after?, tolerance? } } }
	_G.ABUSE = function(cfg)
		local p = Players:GetPlayers()[1]
		local lost, was = 0, hum.Health
		local con = hum.HealthChanged:Connect(function(h) if h < was - 0.01 then lost += was - h end was = h end)
		local out, bad = {}, 0
		local function home() _G.HOME(cfg.Dist or 14) task.wait(0.35) lost = 0 end
		local function after(name, want, tolerance)
			local c = p.Character
			local h, r = c and c:FindFirstChildOfClass("Humanoid"), c and c:FindFirstChild("HumanoidRootPart")
			reply = nil
			ev:FireClient(p, "count")
			local t = os.clock() while not reply and os.clock() - t < 3 do task.wait() end
			local rep = reply or { -1, "?" }
			local busy = (c:GetAttribute("BusyUntil") or 0) > WS:GetServerTimeNow() + 0.05
			local ok = math.abs(lost - want) <= (tolerance or 0.6) and rep[1] == 0 and h and h.WalkSpeed == 16 and r and not r.Anchored and not busy
			if not ok then bad += 1 end
			table.insert(out, (ok and "ok   " or "FAIL ") .. string.format("%s: damage %.1f (want %.1f), parts left %d %s, speed %s, busy %s", name, lost, want, rep[1], rep[2], tostring(h and h.WalkSpeed), tostring(busy)))
		end
		local function cast(m, how)
			ev:FireClient(p, how or "cast", m[1])
			if m[5] then task.wait(m[5]) ev:FireClient(p, "release", cfg.Act, m[1]) end
		end
		for _, m in cfg.Moves do
			local id, wind, dmg, over = m[1], m[2], m[3], m[4]
			home() cast(m) task.wait(over) after(id .. " normal", dmg, m[6])
			home() cast(m, "spam") task.wait(over + 0.2) after(id .. " x6 spam", dmg, m[6])
			home() ev:FireClient(p, "cast", id) task.wait(wind * 0.5 + 0.05) p.Character:SetAttribute("StunnedUntil", WS:GetServerTimeNow() + 0.6) task.wait(over) after(id .. " stunned", 0)
			home() ev:FireClient(p, "cast", id) task.wait(wind * 0.5 + 0.05)
			do
				local r = p.Character.HumanoidRootPart
				local a = Instance.new("Attachment", r)
				local lv = Instance.new("LinearVelocity")
				lv.Attachment0, lv.MaxForce, lv.VectorVelocity = a, 1e6, Vector3.new(0, 5, -10)
				lv.Parent = r
				task.delay(0.15, function() lv:Destroy() a:Destroy() end)
			end
			task.wait(over) after(id .. " knocked", 0)
			home() ev:FireClient(p, "cast", id) task.wait(wind * 0.5 + 0.05) ev:FireClient(p, "class", cfg.Other or "ReggieStar") task.wait(over) after(id .. " class change", 0) ev:FireClient(p, "class", cfg.Class) task.wait(0.8)
			home() ev:FireClient(p, "bad", id) task.wait(0.2) if cfg.Act then ev:FireClient(p, "act", cfg.Act) end task.wait(over) after(id .. " bad aims", 0)
		end
		for _, m in cfg.Moves do
			home() ev:FireClient(p, "cast", m[1]) task.wait(m[2] * 0.5 + 0.05)
			local was2 = p.Character
			was2:FindFirstChildOfClass("Humanoid").Health = 0
			local t = os.clock() while (p.Character == was2 or not p.Character or not p.Character:FindFirstChild("HumanoidRootPart")) and os.clock() - t < 12 do task.wait(0.1) end
			task.wait(1.2)
			after(m[1] .. " death", 0)
		end
		con:Disconnect()
		return string.format("%s: %d bad of %d\n", cfg.Class, bad, #out) .. table.concat(out, "\n")
	end
	return "server ready"
end
return T
