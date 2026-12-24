---
tags: [system, ui, round]
created: 2026-12-24
---
# Boss and Map Reel
What everybody sees in the last 15 seconds before a round. Part of [[Master Overhaul - Progress]] (phase 2). Older version: [[Event Roll and Boss Spin]].

1. **Boss reel (5.4 s).** The players of the server roll by: head, name, chance. Your own cards have a gold frame. It slows down, creeps onto the winner, slides into the middle of the card. Red frame, name in big letters, which boss it is, 20,000 health, and "YOU ARE THE BOSS" or "YOU ARE A SORCERER". Shown for 2.2 s.
2. **Map reel (3.6 s).** The boss stays as a plate on top, the maps roll by with picture and name. The one it stops on **is the one that loads**. Shown for 2.4 s.

The Shibuya Incident still turns the first landing into its announcement; that round is always played in the city, and the second reel stops there too.

## How it works
- The server decides everything before the first card moves (`EventService.Roll`): who (weighted, as before), and `MapService.Draw`, which **locks** the map until the round has loaded it. Nothing can change it in between, not even the MAP button of the developers. Round called off -> `MapService.Release`.
- The payload holds both reels as lists, the landing card, where on the card the marker stops (close to the edge = tension), start time and length. The client (`EventSpinUI`) only plays it. A winner is named only if the attribute `NextBossUserId` agrees, the map only if `NextMap` agrees.
- Only the ten or so cards on the screen exist; they are filled again while the reel runs. (Before: 44 cards with 10 objects each.)
- Reduced motion (Roblox setting): no shaking, no popping.
- Times: `EventConfig.Spin` (`Validate` complains if they do not fit into LeadTime).

## A new map
A model in `ServerStorage.Maps`, one entry in `Shared.MapList` (name, line, colour, pictures 640 x 376) and its name in `Order`. The reel and the draw pick it up by themselves.
Pictures: vault `Assets/VFX/Flame/overhaul/Map*.png`, ids 76863517439259, 74147089531901 (city), 111259857455733, 91881331317454 (quarry). They belong to Godzill0102 and need the same permission as the other pictures before publishing ([[Bugs]] #85).

## A second boss
The reel shows the boss named by the player attribute `BossKit` (Sukuna if there is none). As soon as something sets it before the roll, name and colour change by themselves.

Tested: 4 real rounds in a row, map on the reel = map that loaded, every time. Shibuya version, the view of the boss and of the others, no errors. Not tested: a real phone.
