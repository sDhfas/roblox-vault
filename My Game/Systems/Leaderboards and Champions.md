---
tags: [system, lobby]
created: 2026-12-24
---
# Leaderboards and Champions
Back to [[00 Start Here]]

> The user, 24 Dec: "add the top 3 of every leaderboard and display their avatars" and "the top 1 donator will recieve sorcerer killer"

- **TOP DONATORS**, **MOST WINS**, **ROUNDS SURVIVED** all count now. A win and a survived round count when a round is really over (`MatchService.OnMatchCompleted`), stores `MostWins_v1` and `RoundsSurvived_v1`.
- **Champions:** the first three of each board stand in front of it on a golden, a silver and a bronze stone, with their real avatars and their number. They are only rebuilt when somebody changes.
- **No. 1 donator = Sorcerer Killer.** He gets him at once, without a restart, and keeps him for as long as he is No. 1. Somebody passes him: gone, his own class comes back. A small button in the lobby puts him on and off. The sign over the donation box says it.
- `Services.RecordService`, `Services.LobbyStatues`, `Services.KillerService`, `StarterPlayerScripts.KillerPass`, `DonationService.First()`.

**Tested** with made-up numbers in Studio. **Not tested:** the stores, a real donation.
