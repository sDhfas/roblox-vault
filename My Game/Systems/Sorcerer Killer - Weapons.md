---
tags: [system, character, combat]
created: 2026-12-24
---
# Sorcerer Killer: his weapons
Back to [[00 Start Here]] · how he walks and draws: [[Kurogane - R6 weapons and movement]] · drawings: [[Drawn Effects (Ink)]]

In the scripts he is still `Kurogane`, his shown name stands in `Shared.CharacterNames`. **The names of the three weapons: `ReplicatedStorage.CHANGE_NAMES_HERE`.**

> [!note] The user, 2026-12-24, 14:21
> "sorcerer killers m1s are messed up he like flips his blade whenver he is done m1ing eh also doesnt have 3 special abilities per weapon he brings out the staff is 3 nunchucks its m1s look bad and the daggers m1s look horrible fix all of this"

## With empty hands (user, 24 Dec 21:22)
> "Sorcerer killers base kit should have him aka when he has no weapons pulled out physical attacks like rushdowns and stuff instead of pulling out weapons"

| Key | Move | Damage | Cooldown | In short |
|---|---|---|---|---|
| 1 | **Rushdown** | 6 6 7 6 8 9 20 = 62 | 16 s | he is on somebody up to 38 studs away and hits seven times, the last one is a kick. Nobody there: one long straight, 18 |
| 2 | **Falling Axe** | 56, 36 at the rim | 20 s | up, over, and down heel first where he points |
| 3 | **Blind Side** | 11 11 13 28 = 63 | 23 s | gone, and there: from the left, from the right, from behind, from above |
| 4 | **Breaker** | 86 near, 48 far | 30 s | everything stands still, then one straight |

He is far stronger than the others on purpose (paid, and the prize of the No. 1 donator): about twice their damage with every key. Numbers `Shared.KuroData`, server `Services.KuroHands`, looks `Shared.KuroFists`, clips `Shared.BlenderKuro5` (`Assets/Night 2026-12-24/k23_sources.zip` and `k23_clips.zip`).

**The pistol is key 4 only while he holds a weapon:** he tosses the weapon to the other hand, the creature spits the pistol out, he catches it and shoots.

## Keys
- **Z, X, C** or the three buttons at the left: katana, dagger, staff. The same key again puts it away.
- **1, 2, 3** belong to the weapon in his hand, **4** is the pistol. With empty hands: see above.
- He keeps the weapon while he uses its abilities.
- **One weapon at a time** (user, 24 Dec 16:47). Another weapon, or the pistol, while he holds one: he puts it away, the creature digests it, then the other one comes by itself (the button says NEXT, press it again and he does not want it any more). Bars under the names show the digestion. Until it is over nothing comes out, but he can fight with his fists, run and dash.

| | takes out | back down its throat after | then digests |
|---|---|---|---|
| Katana | 2.1 s | 1.10 s | 2.0 s |
| Dagger | 1.6 s | 0.75 s | 1.5 s |
| Staff | 2.6 s, three pulls | 1.53 s, three gulps | 2.0 s |
| Moves of the empty hand | in the move | in the move | 0.9 s |

`KuroData.Carry`, `Quick`, `QuickDigest`. Attributes of his character: `KuroWeapon`, `KuroDrawUntil`, `KuroDigestUntil`, `KuroNext`.
- **The staff** ([[Bugs]] #131): three pulls, then the wrist brings the two loose rods past his right side to his front and his left hand takes the last one out of the air 0.7 s after the mouth has let go (`KuroRope`: `Swing`, `Catch`).
- **Q** is his own dash, a flash step like Kagari's: 24 studs ahead, 18 back, 19 to the sides, every 2.2 s, no damage (`KuroData.Dash`, `Shared.FlashDash`).
- He stands still for 25 s: he goes down, gathers himself, and is on his left, on his right, and where he was.

| Weapon | 1 | 2 | 3 |
|---|---|---|---|
| Katana | **Phantom Arc** 12 + 17, 20 s | **Passing Cut** 22, 15 s. 32 studs through everybody, it opens a moment later | **Sky Splitter** 10 + 20, 22 s. Up through them, then a line of 24 studs over the floor. Whoever is still in the air comes down with it |
| Dagger | **Null Break** 7 + 10, 17 s. Breaks what somebody is winding up | **Reel In** 8 + 12, 18 s. 46 studs on the chain, pulls one player to him. A boss is too heavy: he flies to the boss | **Chain Eclipse** 3 x 5 + 11, 20 s. Round him, 12.5 then 14 studs |
| Staff | **Threefold Crush** 34, 22 at the rim, 24 s | **Rattling Storm** 4 x 4 + 12, 17 s. He walks into them | **Full Extension** 24 near, 15 far, 14 s. 21 studs, throws them back |

The table shows the cooldowns until 24 Dec, 21:22. Since the balance update they are about a third longer, the numbers that count are in `KuroData`.
Strokes: katana 6 7 7 6 10, dagger 7 7 8 14, staff 7 7 8 14. The same numbers and gaps as before. The last one with the dagger goes into the throat (user: "should be a lethal throat stab"): one point, one thin line, the world black and white for a blink, then he tears it out to the side.

**The staff since 24 Dec, 21:22:** the first rod is in his right hand, the other two hang from it like weights on a rope and drag over the floor behind him (`KuroRope`). It never comes back into both hands. The fourth stroke swings one arm.

## Where things are
| What | Where |
|---|---|
| All numbers | `Shared.KuroData` (times say which moment of the clip they belong to) |
| What happens | `Services.KuroService` (table `HELD`) |
| Which keys | `Shared.ClassData`: `Classes.Kurogane.Weapons`, `KitFor` |
| Weapon in his hand, rest, strokes | `Shared.KuroFX` |
| Looks and sounds of the abilities | `Shared.KuroMoves` |
| Body clips | `Shared.BlenderKuro2` (strokes), `Shared.BlenderKuro3` (abilities), made by `kuro20.py` and `export20.py`. `Shared.BlenderKuro4` (taking out, putting away, throat stab, flash step), made by `Assets/Animation/k22/kuro22.py` and `export_kuro.py` |
| The staff on its way out and in | `Shared.KuroRope`, tried outside the game with `Assets/Animation/k22/rope` (README there) |
| The creature: pulls, swallows, digests | `Shared.CurseWorm` (`Reach`, `Swallow`, `Digest`) |
| Flash step | `Shared.FlashFX`, drawings `KuroBlur` and `KuroRush` (`Assets/VFX/Ink/kuro4_draw.py`) |
| Drawings | `MoveFX.Ink.Kuro*`, made by `kuro2_draw.py`, `kuro3_draw.py` |
| Buttons, keys, hotbar | `StarterPlayerScripts.KuroLoadout` |

Sources: `Assets/Night 2026-12-24/kuro.zip`, `ink.zip`, `k22_clips.zip`.

## The flip, so that nobody builds it in again
After a stroke the edge pointed down, but the rest pose had the edge up. So the blade rolled half round its own length in a tenth of a second, after nearly every stroke. Now `KuroFX` asks which way is shorter (`READY` or `READY * OVER`) and takes its time (0.1 to 0.42 s), and every clip brings the weapon home without rolling. `run20.py` measures it ("roll").

## Clipping, measured
`NightProbe` (`ServerStorage.Backups.TestTools_20261224`) looks at every picture in the game: how deep is the middle line of every visible piece inside his body? In studs, the hand that holds it does not count.

| | before | now |
|---|---|---|
| Katana out | head 0.28, forearm 0.36 (half a second) | head 0.09 (1 picture), forearm 0.17 |
| Katana in | head 0.32 (26 pictures) | forearm 0.23, while he pushes the grip in |
| Dagger out / in | leg 0.18 to 0.38 (its chain) / head 0.18 | head 0.07 (1 picture) / forearm 0.27 (4 pictures) |
| Staff out | chest 0.41 (half a second), head 0.27, forearm 0.49 | forearm 0.15 (6 pictures) |
| Staff in | head 0.11, forearm 0.49 | forearm 0.15 |

The staff: 17 times taken out and put away with the meter, and 300 times taken out outside the game with 30 to 144 pictures a second: nothing in head, chest, legs or the other arm. The forearm is the one that holds the weapon. In about one of twenty a loose rod still makes a small jump on its way round (seen in the numbers only).
**Still open:** strokes and abilities with the staff (the end of the first rod in his chest for a few pictures, up to 0.4).

## Tested
- Alone on dummies: every stroke and ability by damage, stun at two moments of every ability, pistol with every weapon, stow, change, other class, death.
- Four clients on one PC, both maps, bots that change weapons every eleven seconds: one error found (the hit flash, [[Bugs]] #124) and fixed, two more runs of two rounds without any error.
- **Not tested:** real people, a phone, how the sounds sound.
