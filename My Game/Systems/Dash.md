---
tags: [system, combat, movement]
created: 2026-12-24
---
# Dash
**Q** (gamepad B, phone: the tile above M1). Every player, every class, also the boss. Part of [[Master Overhaul - Progress]].

- Goes where the movement keys point, without any straight ahead. Which clip plays depends on where the body looks at that moment: ahead (21 studs in 0.37 s), to a side (15 in 0.32 s), back (14 in 0.32 s). Tap A or S together with Q for a side or back dash; with shift lock (Ctrl) they come all the time.
- One cooldown for all directions: 2.2 s, boss 3 s (he gets 12 % further). Pressed up to 0.22 s too early it is kept and comes as soon as it may. One press = one dash.
- Not possible: stunned, held, during a wind-up of a move, before a punch has landed, in the air, in the class roll, in a film, when down.
- A stun, a grab, a hit (more than 3 health) or a wall ends it. A punch or move out of the dash takes the last 0.1 s of speed with it.
- **It protects from nothing.** It only takes you out of the way.

- **Kagari and the Sorcerer Killer have a dash of their own**: gone, and there. `Shared.FlashDash` lends their numbers to `DashData` on their own screen and draws it, everything here stays as it is. The way is checked on the server (`KagariService.onDash`, `KuroService.onFlash`).

## How
| Part | What |
|---|---|
| `Shared.DashData` | every number, the speed curve, which clip fits |
| `Shared.DashClips` | the body (R6). Made with our own scripts, not Blender (Blender was not reachable at night): vault `Assets/Animation/dash/dash.py` -> `export_dash.py`. Left = right mirrored, forward has a mirrored twin |
| `Shared.DashFX` | clip, six cubes of dust in the colour of the floor, three thin lines of air, one whoosh (`SFX.swing3`, Roblox library) |
| `Controllers/DashController` | key, checks, a `LinearVelocity` on the flat plane (stairs and gravity keep working), tile with cooldown, a small push of the view (off with reduced motion) |
| `Services/DashService` | checks and cooldown again, tells everybody within 260 studs. The anti-cheat limits (34 studs/s + 60) are wide enough for it |

Tested: 8 directions, wall, second press inside the cooldown, 40 faked messages (none got through), seen by all other players, punch out of the dash, boss's dash. Not tested: a real phone, a real gamepad.
