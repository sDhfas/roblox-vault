---
tags: [prompt, user]
added: 2026-12-23
---
> [!info] The user's own text, unchanged (the end was cut off in the file he sent). What came out of it: [[Shop System]]. His answer to the plan, 15:07: "all look good excpet the footstep one replace that with something less clutterlike also on top of adding 6 gold gamepasses that give you an instan amount of gold while increasing make sure to add like 2 release budnles with spins and crates and titlesd also add 2x luck gamepasses". Back to [[References Index]]

# JJK Roblox Game — Complete Premium Shop, Gamepasses, Release Bundles & Code Redemption System

I want you to design and implement a complete, highly polished shop system for my Jujutsu Kaisen Roblox game. This should feel like a professional, high-quality shop from a successful anime fighting game. I want players to open the shop and immediately feel that the products are exciting, valuable, and worth considering.

**IMPORTANT: Do not just create a UI mockup. I want the entire shop system to be functional, properly integrated into the existing game, and visually consistent with the rest of the game's design.**

## 1. First, Examine the Existing Game

Before making any changes:

- Examine the existing UI, menus, fonts, colors, backgrounds, buttons, animations, icons, and overall visual style.
- Look at the existing shop-related systems, currency systems, player data, purchase handling, and inventory systems.
- Identify how the game currently handles UI scaling, transitions, and interactions.
- Reuse existing systems and assets wherever appropriate.
- Make sure the new shop looks like it was originally designed as part of the game.

Do not introduce an entirely different visual style. The shop should match the rest of the game perfectly.

## 2. Main Shop UI

Create a large, polished shop interface that players can open and navigate easily.

I want the shop to have a premium anime-inspired appearance, with:

- Smooth opening and closing animations.
- High-quality transitions between shop sections.
- Beautiful product cards with detailed artwork or icons.
- Subtle animated backgrounds and visual effects.
- Smooth hover effects and button feedback.
- Clear product descriptions and pricing.
- Attractive purchase buttons.
- Proper spacing, alignment, and UI scaling.
- A clean layout that does not feel overcrowded.

The shop should feel exciting and rewarding to browse.

Do not overuse particles, glowing effects, or animations. Everything should feel intentional and professionally designed.

## 3. Gamepasses Section

Create a substantial selection of gamepasses that give players different reasons to purchase something.

Come up with a variety of creative, desirable gamepasses that make sense for a JJK boss-survival game.

Consider categories such as:

- Convenience and quality-of-life perks.
- Exclusive cosmetics and visual effects.
- Currency and progression bonuses.
- Special titles, name effects, and player customization.
- Exclusive animations and emotes.
- Additional customization options.
- Other interesting perks that fit the game's mechanics.

I want a good variety rather than several gamepasses that essentially do the same thing.

For every gamepass:

- Give it a memorable name.
- Create an appealing icon or visual representation.
- Write a short but convincing description.
- Clearly display its Robux price.
- Explain exactly what the player receives.
- Make the purchase button visually appealing.
- Display an appropriate ownership indicator if the player already owns it.

**Make the gamepasses feel like amazing deals.**

Use attractive presentation, well-designed product cards, clear value comparisons where appropriate, and compelling descriptions. Make the benefits easy to understand.

However, do not misrepresent prices, invent discounts, or advertise benefits that are not actually implemented.

Make sure all gamepass purchases use Roblox's proper MarketplaceService gamepass ownership and purchase handling. Do not simply grant benefits because a player clicks a button.

## 4. Currency Section

Create a dedicated currency area inside the shop.

This section should make it easy for players to understand their current currency balance and obtain more currency.

Include:

- A prominent display of the player's current currency.
- A recognizable currency icon.
- Several currency purchase options.
- Different currency package sizes.
- Attractive product cards for each package.
- Clear pricing and reward amounts.
- A visually emphasized recommended package, if appropriate.
- Smooth purchase interactions.

Make the currency section feel like an actual part of the shop rather than an afterthought.

Before implementing this, inspect the existing currency system and determine what currency the game already uses. Do not create a second, disconnected currency system.

If currency purchases use Robux, implement them using the appropriate Roblox Developer Product system and secure server-side receipt processing.

## 5. Three Exclusive Release Bundles

Create exactly **THREE special Release Bundles**.

These should be some of the most visually appealing products in the entire shop.

I want them to feel like limited launch packages that give players a collection of valuable rewards.

Each bundle should:

- Have its own unique name and theme.
- Have custom artwork or a visually impressive icon.
- Contain multiple rewards.
- Clearly list everything included.
- Display its Robux price.
- Communicate the value of the bundle honestly.
- Have a unique purchase button.
- Have a satisfying purchase confirmation.
- Be visually distinct from ordinary gamepasses.

Make the three bundles feel progressively different in value and content. They should not just be three copies of the same bundle with different prices.

Possible rewards include:

- Exclusive titles.
- Currency.
- Cosmetic effects.
- Exclusive emotes.
- Special kill effects.
- Unique name effects.
- Other rewards that fit the existing game.

Feel free to come up with better rewards that fit the game.

**Important:** Inspect the existing game and only include rewards that you can actually implement. Do not advertise placeholder rewards as if they are functional.

Use the correct Roblox purchase type for each bundle. Since bundles may contain multiple rewards, use secure Developer Product receipt handling unless there is a strong reason to use another supported purchase method. Prevent duplicate reward grants.

## 6. Promo Code Redemption Bar — VERY IMPORTANT

At the absolute bottom of the shop, create a dedicated, fully functional code redemption section.

I specifically want a bar where players can type in promotional codes.

The design should include:

- A text input where players can enter a code.
- A clearly visible Redeem button.
- A polished background and border that match the shop.
- A placeholder such as "Enter a code..."
- Smooth hover and click animations.
- A satisfying redemption animation when a code works.
- Clear feedback when a code is invalid or already redeemed.

The code redemption bar must be located at the very bottom of the entire shop interface, beneath all other shop sections.

### Code System Functionality

Do not make this a fake UI.

Create a real, server-validated code redemption system.

It should support:

- Multiple promotional codes.
- Different rewards for different codes.
- Currency rewards.
- Cosmetic rewards.
- Other supported in-game rewards.
- Expiration dates or redemption limits where appropriate.
- Per-player redemption tracking.
- Protection against redeeming the same code multiple times.
- Clear success and failure messages.

Store the codes in a clean, easily editable configuration so I can add, remove, or modify codes later without rewriting the entire system.

All validation and reward granting must happen on the server. Never trust the client to decide whether a code is valid or what rewards it gives.

Add reasonable input validation and prevent spam or exploit attempts.

## 7. Shop Navigation and Organization

Organize the shop into clearly distinguishable sections.

I want players to be able to quickly find:

- Gamepasses.
- Currency.
- Release Bundles.
- Promo Code Redemption.

Use a polished navigation system that fits the existing game UI.

Make sure scrolling works properly, especially because the shop will contain multiple products.

The code redemption bar must remain at the very bottom of the shop content, not randomly positioned in the middle or hidden behind another element.

## 8. Purchase Experience

Every purchase should feel satisfying.

Implement:

- Purchase confirmation feedback.
- Loading states while purchases are processing.
- Clear success and failure messages.
- Ownership checks.
- Prevention of accidental repeated purchase prompts.
- Proper reward granting after confirmed purchases.
- UI updates after a successful purchase.

Use Roblox MarketplaceService correctly.

For Developer Products, use ProcessReceipt as the authoritative purchase confirmation and reward-granting mechanism. Make receipt processing idempotent so players cannot receive duplicate rewards from the same receipt.

For Gamepasses, verify ownership through Roblox's supported ownership checks.

Never grant paid rewards simply because a client reports that a purchase succeeded.

## 9. Visual Polish and Presentation

This is one of the most important parts of the task.

I want the shop to look genuinely impressive.

Pay attention to:

- Consistent typography.
- Consistent colors.
- Product card layouts.
- High-quality icons and artwork.
- Subtle gradients and borders.
- Proper use of lighting and glow effects.
- Button animations.
- Hover feedback.
- Purchase animations.
- Scrolling behavior.
- UI responsiveness across different screen sizes.

The shop should look like it belongs in the same game as the existing menus and HUD.

Do not make it look like a generic Roblox simulator shop.

Use the game's JJK theme to give the shop its own identity. You can incorporate subtle cursed-energy-inspired visual details, but keep the interface readable and clean.

## 10. Technical Requirements

This must be properly integrated into the existing game.

- Keep the implementation modular and organized.
- Reuse existing systems where possible.
- Keep all important purchase validation server-side.
- Use RemoteEvents and RemoteFunctions securely.
- Prevent client-side reward manipulation.
- Make sure player data saves correctly.
- Make sure owned gamepasses and purchased rewards persist as intended.
- Avoid duplicate connections and unnecessary loops.
- Avoid memory leaks.
- Make sure the UI works on PC, mobile, and other supported screen sizes.
- Ensure the shop does not interfere with existing gameplay or other UI.

Do not break existing systems while implementing this.

## 11. Final Testing and Quality Check

After implementation, thoroughly test the entire system.

Verify that:

- The shop opens and closes correctly.
- All sections display properly.
- Scrolling works.
- Every gamepass displays the correct information.
- Gamepass ownership is detected correctly.
- Currency packages use the correct purchase system.
- All three Release Bundles work.
- Bundle rewards are granted correctly and only once.
- The currency display updates correctly.
- Valid codes redeem successfully.
- Invalid codes display an appropriate error.
- Already-used codes cannot be redeemed again.
- Code rewards are granted correctly.
- Player data persists after leaving
