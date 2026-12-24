---
tags: [overhaul, progress]
started: 2026-12-24 01:09
updated: 2026-12-24
---
# Master Overhaul: progress (night of 2026-12-24)
Back to [[00 Start Here]] · the user's text: [[PROMPT - Master Overhaul (2026-12-24)]] · log: [[Changelog]]

> [!important] For the friend and his Claude
> Ac3sz's Claude works through a big overhaul of the whole game tonight, in the same place, live. **Toji / Kurogane / Grand Patron are not touched.**
> Shared scripts only get small find-and-replace edits on their current source. Every one is listed below under "Lines in shared scripts". The state before is place version 509 and `ServerStorage.Backups.BeforeOverhaul_20261224`.

> Whoever picks this up: read this note, then "Exact next action".

## Checklist
- [x] **1 Combat:** dash · every boss 20,000 health · damage by number of survivors · balancing report ([[Boss Balance]], [[Dash]]) · place v516
- [x] **2 Selection:** boss reel · map reel ([[Boss and Map Reel]]) · place v518
- [x] **3 Screens:** boss health bar ([[Boss Health Bar]]) · daily wheel with real rewards ([[Daily Spin]]) · place v521
- [x] **4 Auras:** calmer looks, bugs, five-player test ([[Aura System]]) · place v527
- [ ] **5 Crates:** lobby crates = real crates · crate spin · Free / Gold / Robux · Skip pass · Auto Roll
- [ ] **6 Daily emotes**
- [ ] **7 AFK world**
- [ ] **8 All maps:** collisions, floating things, ways out
- [ ] **9 Plants**
- [ ] **10 Animation audit**
- [ ] **11 Test everything together**
- [ ] **12 Final report**

## Exact next action
Phase 5: read `AuraUI` (crate page, reel), look at the lobby chests and the real crate models, then: lobby crates, reel, three roll slots, skip pass, Auto Roll.

## Lines in shared scripts
Every original is in `ServerStorage.Backups.BeforeOverhaul_20261224`.
- **Config** Boss.MaxHealth 20000 · **EventConfig** Boss.Health / Team / Damage.Small, `TeamDamage(n)`, MinDamageForReward 200
- **DamageService** team multiplier (last step), listeners also get `raw`, a killing blow counts only what was left · **EncounterService** team size instead of a changing boss health
- **AuraService, KashimoService** one line each in `onDamage`: bars use `raw` · **StatusService** the boss can't be stunned for ever · **CombatService** finishers use `ChainTime` · **YukiService** the whip too
- **EventConfig.Spin** new times, second reel · **EventService** sends the map reel, `Kit` = which boss (reads the player attribute `BossKit`, so Kagari shows by herself once something sets it) · **MapService** draws and locks the map · **EventSpinUI** rewritten (mine)
- **Main** + DashService, HitNumberService · **Client** + DashController, HitNumbers · **Remotes** names · **VoxelUI** + DashTile
- **BossHUDController** rewritten around the new `BossBar` · **UIController** announcements stand under the bar · **WheelController** rewritten (real rewards) · Main + DailyService · Client + DailyController · Remotes + DailyAction, DailyState, DailyResult
- **AuraFX, Kit, Looks (4), Aura.Visuals** calmer · **AuraService, AuraController, AuraFX** ask `ClassData.BossKitOf` whether somebody is a boss
