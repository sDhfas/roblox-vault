---
tags: [reference]
---
# Sukuna Arrives title card
Back to [[References Index]] · [[Changelog]] · [[REF - Red Hour rooftop]]

![[REF_sukuna_arrives_titlecard.gif]]

User reference (2026-12-12) for the phase 1 boss arrival. Black screen, white serif "8:31 P.M." above "RYOMEN SUKUNA" in red + "ARRIVES" in white.

## How it's used
- `StarterPlayerScripts.Controllers.SukunaArrival` rebuilds it as UI (Garamond, red #D0262C). Shown to **every** player after the roll, 0–3.9 s, then fades into the veil shot.
- Time text lives in `EventConfig.Roles.Arrival.Time` ("8:31 P. M.", hair space so the dot doesn't sit under the M).
- Boom SFX (heavy_slam) lands with the red line at 1.25 s.
