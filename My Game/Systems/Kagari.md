---
tags: [system, boss]
created: 2026-12-24
---
# Kagari, the boss of the quarry
Back to [[00 Start Here]] · map: [[Quarry Map]] · health and team damage: [[Boss Balance]]

The spin draws the map first. If it is the quarry, the boss is Kagari ([[Boss and Map Reel]], `EventConfig.Boss.KitByMap`). Then it draws the player who gets her body and her moves. 20,000 health like every boss.

> [!note] The user's words
> "dont call them maki or jinichi" · "The boss sword girl should be a fast flashy character who is flash stepping quickly onto them and stabbing them" · "i want realistic sword sounds" · "she seems a bit lacking for a boss in her moves. Make her dash better"

## Her look
Head, shirt and trousers from the catalog (the user's links), skin in the colour of the head, no gloves, no belts, no model of our own. Sword at 0.80 of its first size (it was 0.54 until the user said on 24 Dec, 21:22: "make the sword that kagari uses bigger"), it is in the sheath on her back until she draws it in the entrance, afterwards the empty sheath stays there. `Services.CharacterLook`, `ReplicatedStorage.Characters.Kagari`.

> [!warning] Never leave an accessory anchored in `Characters.Kagari.Model`
> On 24 December one was, and she could not walk for three hours. `CharacterLook.quiet` lets go of everything now.

## White and black
All her effects are white and black (user, 24 Dec 21:22: "Kagari should have white and black vfx not pink"). The pink ones are in `ServerStorage.Backups.Ink_20261224_pink`.

## How she moves
She stands, walks and runs with the clips of the Sorcerer Killer (user, 24 Dec 16:47: "sorcerer killer and kagari should share most animations like idle run and walk"): `Shared.CharacterBody`, `Styles.Kagari`. The sword trails low behind her. Every clip of hers begins and ends in that stance. She holds the sword like him, too, and it drags over the floor behind her (`Shared.BladeDrag`).

## Moves
| Key | Move | In short |
|---|---|---|
| Q | Dash | 32 studs ahead, 25 back, 26 to the sides, cuts whoever stands in the way (5) |
| 1 | Flash Step | gone, and behind the line she has cut, up to three times, at the end a lance |
| 2 | Relentless Assault | steps from one side to the other, seven times, then all cuts open at once |
| 3 | Vanishing Counter | she waits. Whoever hits her now gets it back from behind. Nobody does: a cut like a half moon |
| 4 | Falling Edge | up, and straight down with a wave over the floor |

> [!important] One phase only (user, 2026-12-24, 16:17)
> "neither of the bosses will have a 2nd phase". The film at half of her health, the stronger forms (`BlinkA`, `FlurryA`, `CounterA`) and the fifth move **Awakened Rush** belonged to it and are not used. They are still in the scripts: `EventConfig.Boss.Phase2.On`.

M1: three quick cuts and one long one. With the longer sword she reaches further (10 to 10.8 studs instead of 8.6 to 9.4) and stands a step further away from whoever she hits.

## Where things are
`KagariService`, `KagariRound` (the round), `Shared.KagariData / KagariFX / KagariFilm`, her dash `Shared.FlashDash` (she shares it with the Sorcerer Killer), clips `Shared.BlenderKagari2, 3, 4` (Blender: `Assets/Animation/k22/kag20.py`). Her name: `ReplicatedStorage.CHANGE_NAMES_HERE`, the names of her moves: `Shared.CharacterNames`. Sounds: `Shared.SFX`, rows `steel_*`, only recordings of real blades.

## Her entrance
Her name on black, a cut goes through it, the halves open like doors. She comes up the street with a head in her left hand, one sees her steps and what hangs beside them. She stops, lifts it once, looks at it, and tosses it to the side. Her right hand goes over her shoulder and closes round the grip, the blade slides out of the sheath on her back, one cut, and the point stands still in front of one's eyes. No blood, nothing to see where the neck was. The questionnaire of the experience should still say "violence".

| Second | What | Number |
|---|---|---|
| 0 | the card with her name | `KagariData.Arrive.Card` 2.9 |
| 2.9 | she walks, 4.2 studs a second (the clip fits exactly that, her feet do not slide) | `Walk` 3.6 |
| 7.4 | toss | `Toss` |
| 7.9 / 8.5 | hand on the grip / the blade is out | `Grip`, `Out` |
| 8.7 / 9.2 | cut / the point | `Cut`, `Point` |
| 10.9 | the round goes on | |

## Try it
Dev buttons in the lobby: MAP -> QUARRY, then FORCE START. Alone you are always the boss.

## Tested
- Alone: every move by damage, all four dashes, the entrance looked at picture by picture (24 Dec evening), one whole round in the quarry.
- 4 clients on one PC, whole rounds, counter against bots that attack her: works, no error in her scripts.
- **Not tested:** a phone, a live server, real people.

## Gone again
Iwao, the fighter with the giant fists, was in for a few hours and went out on the user's word (24 Dec, 11:23). Backups: `ServerStorage.Backups.FistGuy_20261224`, `BossModels_20261224`, `Gear_20261224`.
