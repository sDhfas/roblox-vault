---
tags: [system, character, combat]
created: 2026-12-24
---
# Sorcerer Killer: his weapons
Back to [[00 Start Here]] · how he walks and draws: [[Kurogane - R6 weapons and movement]] · drawings: [[Drawn Effects (Ink)]]

In the scripts he is still `Kurogane`, the shown name stands in `Shared.CharacterNames`.

> [!note] The user, 2026-12-24, 14:21
> "sorcerer killers m1s are messed up he like flips his blade whenver he is done m1ing eh also doesnt have 3 special abilities per weapon he brings out the staff is 3 nunchucks its m1s look bad and the daggers m1s look horrible fix all of this"

## Keys
- **Z, X, C** or the three buttons at the left: katana, dagger, staff. The same key again puts it away.
- **1, 2, 3** belong to the weapon in his hand, **4** is the pistol. With empty hands: Snapshot, Null Break, Phantom Arc, Threefold Crush as before.
- He keeps the weapon while he uses its abilities. For the pistol the creature takes it and gives it back.

| Weapon | 1 | 2 | 3 |
|---|---|---|---|
| Katana | **Phantom Arc** 12 + 17, 20 s | **Passing Cut** 22, 15 s. 32 studs through everybody, it opens a moment later | **Sky Splitter** 10 + 20, 22 s. Up through them, then a line of 24 studs over the floor. Whoever is still in the air comes down with it |
| Dagger | **Null Break** 7 + 10, 17 s. Breaks what somebody is winding up | **Reel In** 8 + 12, 18 s. 46 studs on the chain, pulls one player to him. A boss is too heavy: he flies to the boss | **Chain Eclipse** 3 x 5 + 11, 20 s. Round him, 12.5 then 14 studs |
| Staff | **Threefold Crush** 34, 22 at the rim, 24 s | **Rattling Storm** 4 x 4 + 12, 17 s. He walks into them | **Full Extension** 24 near, 15 far, 14 s. 21 studs, throws them back |

The first ability of each weapon is the same as with empty hands (same damage, one cooldown for both), it only begins sooner.
Strokes: katana 6 7 7 6 10, dagger 7 7 8 14, staff 7 7 8 14. The same numbers and gaps as before.

## Where things are
| What | Where |
|---|---|
| All numbers | `Shared.KuroData` (times say which moment of the clip they belong to) |
| What happens | `Services.KuroService` (table `HELD`) |
| Which keys | `Shared.ClassData`: `Classes.Kurogane.Weapons`, `KitFor` |
| Weapon in his hand, rest, strokes | `Shared.KuroFX` |
| Looks and sounds of the abilities | `Shared.KuroMoves` |
| Body clips | `Shared.BlenderKuro2` (strokes), `Shared.BlenderKuro3` (abilities), made by `kuro20.py` and `export20.py` |
| Drawings | `MoveFX.Ink.Kuro*`, made by `kuro2_draw.py`, `kuro3_draw.py` |
| Buttons, keys, hotbar | `StarterPlayerScripts.KuroLoadout` |

Sources: `Assets/Night 2026-12-24/kuro.zip`, `ink.zip`.

## The flip, so that nobody builds it in again
After a stroke the edge pointed down, but the rest pose had the edge up. So the blade rolled half round its own length in a tenth of a second, after nearly every stroke. Now `KuroFX` asks which way is shorter (`READY` or `READY * OVER`) and takes its time (0.1 to 0.42 s), and every clip brings the weapon home without rolling. `run20.py` measures it ("roll").

## Tested
- Alone on dummies: every stroke and ability by damage, stun at two moments of every ability, pistol with every weapon, stow, change, other class, death.
- Four clients on one PC, both maps, bots that change weapons every eleven seconds: one error found (the hit flash, [[Bugs]] #124) and fixed, two more runs of two rounds without any error.
- **Not tested:** real people, a phone, how the sounds sound.
