# shop_art

Everything drawn for the shop on 2026-12-23. What it is for: `Systems/Shop System.md`.

| File | What |
|---|---|
| `icons.py` | draws the pixel icons of the shop -> `icons.png` (one picture of all), `icons.lua` (the same as text) and `ShopIcons.rbxm` |
| `ShopIcons.rbxm` | the icons as a model for Studio, uploaded as asset 77891381140305. In the game: `Shared.Shop.Icons` |
| `store_icons.py` | draws the 512 x 512 pictures for Roblox's own store pages and purchase windows |
| `store/` | those pictures: `Pass_<key>.png`, `Pack_<key>.png`, `Bundle_<key>.png`, `Lucky_<key>.png` |
| `store/Donation.png` | the picture of the six donation products ([[Donation Box]]) |
| `ShopIcons.rbxmx` | not used, can be deleted (Roblox doesn't accept this kind of file for uploads) |

A new gamepass or product: add a picture to `store_icons.py`, run it, then see "Robux products" in `Tips and Tricks.md`.

2026-12-24, 23:52: `Slot4` (fourth style slot), `Lucky_L1` and `Lucky_L5` are new. The scripts write into their own folder now. Eight pictures of the daily emotes in `Shared.Shop.Icons` (WaveHand, Clap, Ear, Stretch, Lazy, GetOut, Steps, Cushion) are not in this `icons.py`.
