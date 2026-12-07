---
description: Work out a Pokémon's IVs from its stats with PokeFinderPlus's IV Calculator, using Rare Candies or the Pokémon it defeats (EVs), from Gen 3 to Gen 8.
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 (KOs column from the next release)
checked: 2026-12-07
---

Most guides end the same way: you catch the Pokémon, read its stats, and work out its [IVs](/pokeguideplus/glossary/#ivs)
to find which seed or advance you hit. PokeFinderPlus does this in its **IV Calculator**. This page covers what is the
same in every game from Gen 3 to Gen 8; each guide tells you when to use it.

## Open it {#open}

Click **IV Calculator** in the filters of any Searcher or Generator. When you click **Find IVs**, it fills the IV
filters for you, along with the nature and the species.

1. **Game**, **Pokémon** (and its form if it has several), **Nature**.
2. **Characteristic** (Gen 4 onwards): the line under the stats on the summary screen. It narrows the IVs a lot.
3. **Hidden Power**, if you know its type.
4. One row per stat reading: **Level**, then **HP** to **Speed** as the summary screen shows them.
5. **Find IVs.** Each stat shows the IVs that fit every row. **Next Level** shows the level at which each stat will
   narrow further.

## Narrow the IVs down {#narrow}

At low levels one IV point often doesn't change a stat, so a single row leaves ranges like 10–14. Each new row
narrows them. There are two ways to get one.

### Rare Candies {#rare-candies}

Use a Rare Candy, read the new stats, and add a row with the new level. A Rare Candy gives no EVs, so nothing else
needs to be noted. You need enough Rare Candies to reach the level **Next Level** points to.

### Battling (KOs) {#kos}

Each Pokémon your Pokémon defeats gives it a few **EVs** (effort values), which raise its stats. The **KOs** column
accounts for them, so battling narrows the IVs as well as levelling does.

1. **Row 1** is the stats when you get the Pokémon (caught, hatched or received). It has no EVs yet, so it has no
   **KOs** button.
2. Battle. Note each species defeated and how many.
3. Add a row: the current level (the same one if it didn't level up), the new stats, and in **KOs** the Pokémon
   defeated since the previous row. A horde counts as 5.
4. **Find IVs.**

The KOs column follows the games' rules, but it hasn't yet been run end to end on a console.

At level 20, every 4 EVs in a stat moves it like one more IV point, and a single defeated Pokémon gives 1 to 3 EVs. So
at low levels a few battles, at the same level, can narrow a stat as much as a Rare Candy. The calculator knows how many
EVs each species gives.

**What counts as a KO:**

- A Pokémon your Pokémon battled, as long as yours was still standing when it fainted. If yours fainted first, it gets
  nothing from that one.
- **Gen 3 to 5:** if your Pokémon holds the **Exp. Share**, every Pokémon its team defeats.
- **Gen 6 onwards:** with the **Exp. Share** on, every Pokémon the team defeats, **and every Pokémon you catch**.
- Battles that give no Exp. give no EVs either (Battle Tower and Maison, link battles, Max Raids).

**Keep these out of the way**, because the KOs column doesn't know about them: Macho Brace, the Power items, vitamins
(HP Up, Protein…), wings or feathers, EV-reducing berries, Super Training, and **Pokérus** (a PKRS mark on the summary
screen; it doubles the EVs).

## When the stats take the EVs {#when}

The stats you read must already include every KO you list. When that happens depends on the game:

| Games | The stats change | So read them |
|---|---|---|
| Gen 3 (Ruby, Sapphire, Emerald, FireRed, LeafGreen) and Gen 4 (Diamond, Pearl, Platinum, HeartGold, SoulSilver) | Only at a level-up (in battle or with a Rare Candy), or when the Pokémon is put in the PC | Right after a level-up. Defeats after it go in the next row. At the same level, put the Pokémon in the PC and take it back first |
| Gen 5 (Black, White, Black 2, White 2) | At the end of every battle | On the summary screen after the battle. In Black and White, not in the level-up window during the battle: it misses the Pokémon that caused the level-up |
| Gen 6 (X, Y, Omega Ruby, Alpha Sapphire) and Gen 8 (Sword, Shield, Brilliant Diamond, Shining Pearl) | At the end of every battle | On the summary screen after the battle |

## "No IVs fit row …" {#invalid}

When you have entered KOs and a stat has no IV left, the calculator names the first row that doesn't fit. The usual
causes are:

- A defeated Pokémon you didn't note (or, from Gen 6, a catch).
- Pokérus, or one of the items above.
- A Pokémon counted that your Pokémon didn't battle, or that it battled after fainting.
- Gen 3 and 4: stats read before they took the EVs (see [the table above](#when)).
- A typo in a stat, the level or the nature.

Fix that row's KOs or stats and click **Find IVs** again.
