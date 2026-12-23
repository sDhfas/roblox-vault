-- ServerScriptService/KaiMain (Script) - 2026-12-22
-- Starts Services.KaiService (Sukuna's Dismantle and Cleave). A script of its own so that Main and SukunaService stay exactly as they
-- are while Flame Arrow is being worked on by somebody else. Can become a line in Main's SERVICE_ORDER later.
require(script.Parent:WaitForChild("Services"):WaitForChild("KaiService")).Start()
