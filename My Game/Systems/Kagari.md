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
Head, shirt and trousers from the catalog (the user's links), skin in the colour of the head, no gloves, no belts, no model of our own. Sword at 0.54 of its first size, it hangs on her back in the entrance. `Services.CharacterLook`, `ReplicatedStorage.Characters.Kagari`.

> [!warning] Never leave an accessory anchored in `Characters.Kagari.Model`
> On 24 December one was, and she could not walk for three hours. `CharacterLook.quiet` lets go of everything now.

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

M1: three quick cuts and one long one.

## Where things are
`KagariService`, `KagariRound` (the round), `Shared.KagariData / KagariFX / KagariFilm / KagariDash`, clips `Shared.BlenderKagari, 3, 4`. Names: `Shared.CharacterNames`. Sounds: `Shared.SFX`, rows `steel_*`, only recordings of real blades.

## Her entrance
Her name on black, a cut goes through it, the halves open like doors. A head stands on the street. She comes, takes it by the hair, looks at it, throws it aside, draws the sword from her back and points it at the camera. No blood, nothing to see where the neck was. The questionnaire of the experience should still say "violence".

## Try it
Dev buttons in the lobby: MAP -> QUARRY, then FORCE START. Alone you are always the boss.

## Tested
- Alone: every move by damage, all four dashes, the entrance looked at.
- 4 clients on one PC, whole rounds, counter against bots that attack her: works, no error in her scripts.
- **Not tested:** a phone, a live server, real people.

## Gone again
Iwao, the fighter with the giant fists, was in for a few hours and went out on the user's word (24 Dec, 11:23). Backups: `ServerStorage.Backups.FistGuy_20261224`, `BossModels_20261224`, `Gear_20261224`.
