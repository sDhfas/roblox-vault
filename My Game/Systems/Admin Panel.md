---
tags: [system, admin]
created: 2026-12-24
---
# Admin Panel
Back to [[00 Start Here]]

> The user, 24 Dec 21:27: "Make sure me and my friend are the only ones who have access to the dev abilities and add a admin pannel where i can give my friends everything and the dev pannels by entering their usernames."

- **Who sees it:** only the two accounts in `Shared.Config`, `Dev.UserIds` (inthecenterofsolace, Godzill0102). Button **ADMIN** at the top right in the lobby, on a phone inside the menu. A Studio playtest makes nobody a developer any more (`Dev.AllowInStudio`).
- **How:** type a username, FIND, then
  - **EVERYTHING:** every class, slot, pass, aura and shop item, and the Sorcerer Killer,
  - **DEV MENUS:** FORCE START, MAP, the class list, no cooldowns, the aura menu.
  - The same buttons take it back. Below is the list of everybody who has something.
- It is stored by account number, so a new username changes nothing. Somebody who is online gets it at once, on other servers within a minute.
- Only the two owners can open the panel. Somebody with the DEV menus cannot give anything to anybody (the server checks it).

`Services.AdminService` (store `AdminGrants_v1`), `StarterPlayerScripts.AdminPanel`, question for other scripts: `ClassService.Granted(player, "All" | "Dev")`.

**Tested** in Studio by giving, using and taking back. **Not tested:** the store and other servers (Studio has no access).
