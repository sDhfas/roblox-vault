# Systems Index
Back to [[00 Start Here]] · template: [[_System Template]]

| System | Status | Scripts | Notes |
|--------|--------|---------|-------|
|        | Idea / Building / Done |  |  |
| [[Performance]] | Done | PerformanceController, CutsceneController | mobile optimization pass |
| [[Wind]] | Done | WindController, Config.Wind | trees + shrubs sway one way |
| [[Wheel Spin]] | Done (visual) | WheelController | Daily Spins wheel animation |
| [[Domain Emergence]] | Done | CutsceneController, CutscenePlayer, PortalFX, Shared.CutsceneClips | roll-pad to domain entrance cutscene |
| [[Save System and Match Progression]] | Done (Phase 1) | DataService, MatchProgressService, MatchService, ClassService, Shared.EventConfig | saves + event points |
| [[Shibuya Sukuna Event - Phase 0 Inspection]] | Inspection | n/a | architecture report for the event |
| [[Event Roll and Boss Spin]] | Done (Phase 2) | EventService, EventController, EventSpinUI, Shared.EventConfig | event chance + server roll + spin UI |
| [[Reggie Star]] | Waiting for review | ReggieService, ReggieAim, ReggieController, Shared.ReggieData / ReggieFX / Projectile / TargetCircle | class that replaced Aoi Todo |
| [[Noritoshi Kamo]] | Waiting for review | KamoService, CasterKit, KamoController, Shared.KamoData / KamoBow / KamoFX / BlenderKamo | blood archer class |
| [[SFX Library]] | Waiting for a listen | Shared.SFX, CutsceneFX.Sounds | all combat sounds, how to swap one |
| [[Combat Animation v5]] | Waiting for review | Shared.CombatClips, RigAnimator, AnimClips, BlenderBossCasts, CombatController | stances, M1s, Kamo + Sukuna clips |
| [[Sukuna Cuts]] | Waiting for review | KaiService, KaiClient, Shared.KaiData / KaiFX / SukunaClips / Ragdoll / GetUpClip | Dismantle, Cleave, last M1, ragdolls |
| [[Flame Arrow]] | Done | SukunaService, SukunaFX, MoveController, Shared.SukunaData / FugaFX / FireMesh / CastKit | Sukuna move 3; source files missing |
| [[Four New Classes]] | Waiting for review | RyuService / KashimoService / ChosoService / MechaService, CasterAim, CasterController, Shared.PixelFX and per class Data / FX / Blender | Ryu, Kashimo, Choso, Mechamaru |
| [[Shop System]] | Waiting for review | ShopService, CodeService, CosmeticService, PromoCodes, Shared.Shop / ShopFX / Emotes, ShopUI / ShopController / CosmeticController / QuickMenus | gamepasses, Gold packs, bundles, promo codes, locker, emotes, finishers |
| [[Quarry Map]] | Waiting for review | MapService, QuarryController, DevMap, QuarryBuilder | the second map, how rounds pick a map, what a new map needs |
| [[Donation Box]] | Waiting for review | DonationService, DonateController, Shared.Donate | donation box in the lobby, six amounts, TOP DONATORS board |
| [[Aura System]] | Waiting for review | AuraService, AuraCrateService, PurchaseService, Shared.Aura / AuraFX, AuraController / AuraHUD / AuraUI | 20 auras, 4 crates for Robux, one free, meter, G, dev menu |
| [[Sorcerer Killer - Weapons]] | Waiting for review | KuroService, KuroLoadout, Shared.KuroData / KuroFX / KuroMoves / KuroMotion / KuroRope / CurseWorm / FlashFX / FlashDash / BlenderKuro, 2, 3, 4 | katana, dagger, staff: strokes, three abilities each, one weapon at a time, digestion, flash step |
| [[Kagari]] | Waiting for review | KagariService, KagariRound, Shared.KagariData / KagariFX / KagariFilm / FlashDash / BlenderKagari2, 3, 4 | the boss of the quarry |
| [[Only Bosses Stun]] | Done | StatusService (Slow, Drag), CasterKit | the user's rule, how slows work |
| [[Drawn Effects (Ink)]] | Done | Shared.InkKit / InkMesh, MoveFX.Ink | the drawings every class uses, rules for new ones |
| [[Options Card and Guide]] | Waiting for review | MusicController, Shared.Comfort, OptionsService, LobbyWelcome, FallGuard | sound and camera shake for players, three lines for new players, the net under the city |
| [[Admin Panel]] | Waiting for review | AdminService, AdminPanel | give a username everything or the DEV menus |
| [[Style Slots and Lucky Spins]] | Waiting for review | ClassService, RollService, RollUI, ShopService, OfferUI, Shared.Shop.Catalog | four slots, spins for Gold, lucky spins, first-buy deal |
| [[Leaderboards and Champions]] | Waiting for review | RecordService, LobbyStatues, KillerService, KillerPass, DonationService | three boards, top 3 with avatars, No. 1 donator gets the Sorcerer Killer |
| [[Phone Layout]] | Waiting for review | PhoneHud, TouchLayout, CombatController, MovementController | double tap, one menu button |
| [[Map Check 2026-12-24]] | Done (lobby, city) | tools in the repository | how the maps are checked by script |
