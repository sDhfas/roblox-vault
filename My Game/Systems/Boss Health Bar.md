---
tags: [system, ui, boss]
created: 2026-12-24
aliases: [Boss Bar, BossBar]
---
# Boss Health Bar
Back to [[Systems Index]] · numbers behind it: [[Boss Balance]] · part of [[Master Overhaul - Progress]]

> [!important] No boss has a second phase any more (user, 2026-12-24, 16:17)
> "neither of the bosses will have a 2nd phase". `EventConfig.Boss.Phase2.On = false`. The bar shows no diamond and no "PHASE" then (`Bar.Phase(0)`). Everything the phase needs is still there: `On = true` brings it back.

One bar for **every** boss, top middle, only for people who are in the round. It is drawn (no picture assets).

| What | How |
|---|---|
| Name | big, from `Shared.CharacterNames`; under it the player's name and the boss's title |
| Colour | the boss's own colour from `ClassData.BossKits[kit]` (Sukuna red, Kagari pink ...). A new boss needs nothing here |
| Health | the boss's real `Humanoid.Health` from the server, also as numbers: `13,120 / 20,000` |
| Being hit | the lost piece stays white for a moment and then drains, also while hits keep coming |
| Phase 2 | the diamond on the bar marks where it begins; then embers and the text PHASE II |
| Low health | the frame glows slowly |
| Beginning | the bar unfolds and fills |
| Death | DEFEATED, then it folds up |

- **Scripts:** `Controllers/BossBar` (the drawing: `Build, Boss, Health, Phase, Show, Hide, Dead, Step`), `Controllers/BossHUDController` (when to show what; telegraphs and the phase 2 camera are unchanged).
- Announcements stand under the bar by themselves (`UIController` reads the player attribute `BossBarBottom`).
- **Tested 2026-12-24:** Sukuna and Kagari, storm of hits, phase 2, low health, death, end of the round, no errors. Not tested on a real phone.
