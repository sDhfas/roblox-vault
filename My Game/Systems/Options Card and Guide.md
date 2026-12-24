---
tags: [system, ui, onboarding]
created: 2026-12-24
---
# Options card and guide for new players
Back to [[00 Start Here]]

## Options card
The small music button at the left edge used to mute the music. Now it opens a card: **music** 0 to 5, **effects** 0 to 5, **camera shake** on or off. What a player chooses stays in his save.

| What | Where |
|---|---|
| Button and card | `Controllers/MusicController` (screen `OptionsCard`, made at the first click) |
| What he chose, for every other script | `Shared.Comfort`: `Still()` = no shaking, no flashes, calm films (asks Roblox's own "reduced motion" too). `Loud(level)` |
| Save | `Services/OptionsService`: `data.Options`, remote `Options`, attributes `OptMusic`, `OptEffects`, `OptShake` |
| Loudness | music = the theme's volume, effects = the group `SoundService.SFX`. The films' own sounds are put into that group when a film starts |

> [!tip] New effects
> Before anything shakes or flashes: `if require(Shared.Comfort).Still() then return end`. `MoveVFX` and `CastKit` do that already for everything that goes through `H.shake` and `K.still()`.

`SukunaFX`, `KaiFX`, `DashController` and `BossBar` belong to other Claudes and still ask only Roblox's switch. The shake of the first two is undone by `Comfort` itself (it puts the direction of the camera back). Better one day: one line in each.

## Guide for new players
Three lines at the top of the screen, with an arrow and the distance (`StarterPlayerScripts/LobbyWelcome`). Only for somebody who has never finished a round (`MatchesCompleted` = 0). A click ends it.
1. No class yet: "Roll a class at CLASSES".
2. "Try it on the dummy". Close to it: "Click to hit. Moves: 1 2 3 4", on a phone "Tap M1 to hit, then your moves".
3. "The next round starts by itself", then "One of you becomes the boss".

## Falling out of the city
`Services/FallGuard`: whoever falls under the street or over the edge during a round is put back where he last stood, within a second and without damage. The quarry has the same in `MapService`.

## Tested
Alone in Studio: card, both volumes, save and nonsense from a client, all three lines of the guide, both ways of falling. **Not tested:** a real phone, a live save.
