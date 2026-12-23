-- ServerScriptService/KaiMain (Script) - 2026-12-22
-- Starts Services.KaiService (Sukuna's Dismantle and Cleave) and gives Flame Arrow its new wind-up time (KaiData.Flame). A script of its
-- own so that Main and SukunaService stay exactly as they are while somebody else works on them. Can become a line in Main's SERVICE_ORDER later.
local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
require(Shared:WaitForChild("KaiData")).FlameTimes(require(Shared:WaitForChild("SukunaData")).Flame)
require(script.Parent:WaitForChild("Services"):WaitForChild("KaiService")).Start()
