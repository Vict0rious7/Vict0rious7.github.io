---
description: Which Trainer Shiny Value (TSV) to choose in Diamond, Pearl, Platinum, HeartGold and SoulSilver so Cute Charm encounters come out shiny, and which natures each TSV gives.
status: method-proven
facts:
  You need: IDs you choose on a new game ([ID guide](/pokeguideplus/dppt/tid-starter/)), a Pokémon with Cute Charm
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2
checked: 2026-12-06
---

In the Gen 4 games, a lead with **Cute Charm** makes most wild encounters (about two in three) take the opposite
gender. To do that, the game picks the personality value from a short fixed list: one value per nature. Those values
are tiny numbers, and a personality value is shiny when it is close enough to your IDs. So if your IDs line up with
that list, **those Cute Charm encounters are shiny every time**, with no timing at all.

What decides it is your **Trainer Shiny Value**: TSV = (TID xor SID) ÷ 8, rounded down. PokeFinderPlus shows it
next to every ID result.

## Pick a TSV {#tsv}

Your TSV decides two things: which **gender** of Pokémon comes out shiny (the opposite of your lead's) and which
**natures**. A female lead's list also depends on the target species' gender ratio, so each TSV only works for one
ratio.

**Male lead: female Pokémon of any species**

| TSV | Natures that come out shiny |
|---|---|
| 0 | Hardy, Lonely, Brave, Adamant, Naughty, Bold, Docile, Relaxed |
| 1 | Impish, Lax, Timid, Hasty, Serious, Jolly, Naive, Modest |
| 2 | Mild, Quiet, Bashful, Rash, Calm, Gentle, Sassy, Careful |
| 3 | Quirky |

**Female lead: male Pokémon of 87.5 % male species (most starters, Eevee…)**

| TSV | Natures that come out shiny |
|---|---|
| 6 | Hardy, Lonely, Brave, Adamant, Naughty, Bold |
| 7 | Docile, Relaxed, Impish, Lax, Timid, Hasty, Serious, Jolly |
| 8 | Naive, Modest, Mild, Quiet, Bashful, Rash, Calm, Gentle |
| 9 | Sassy, Careful, Quirky |

**Female lead: male Pokémon of 75 % male species**

| TSV | Natures that come out shiny |
|---|---|
| 9 | Hardy, Lonely, Brave, Adamant, Naughty |
| 10 | Bold, Docile, Relaxed, Impish, Lax, Timid, Hasty, Serious |
| 11 | Jolly, Naive, Modest, Mild, Quiet, Bashful, Rash, Calm |
| 12 | Gentle, Sassy, Careful, Quirky |

**Female lead: male Pokémon of 50 % male species**

| TSV | Natures that come out shiny |
|---|---|
| 18 | Hardy, Lonely |
| 19 | Brave, Adamant, Naughty, Bold, Docile, Relaxed, Impish, Lax |
| 20 | Timid, Hasty, Serious, Jolly, Naive, Modest, Mild, Quiet |
| 21 | Bashful, Rash, Calm, Gentle, Sassy, Careful, Quirky |

**Female lead: male Pokémon of 25 % male species**

| TSV | Natures that come out shiny |
|---|---|
| 25 | Hardy, Lonely, Brave, Adamant, Naughty, Bold, Docile, Relaxed |
| 26 | Impish, Lax, Timid, Hasty, Serious, Jolly, Naive, Modest |
| 27 | Mild, Quiet, Bashful, Rash, Calm, Gentle, Sassy, Careful |
| 28 | Quirky |

A male lead with TSV 0, 1 or 2 covers the most: eight natures, on every species that can be female. TSV 9 is the only
one that works for two ratios.

## Get the IDs {#ids}

Search them in **Gen 4 → IDs** with the **TSV** filter, then hit them on a new game: the
[ID guide](/pokeguideplus/dppt/tid-starter/#ids-seed) shows how for Diamond, Pearl and Platinum. HeartGold and
SoulSilver work the same way with their own intro.

## Use it {#use}

- Lead with a Cute Charm Pokémon of the right gender. In Diamond, Pearl and Platinum the earliest are **Cleffa** in
  Mount Coronet and **Lopunny** (evolve Buneary); both need at least one badge to reach.
- In PokeFinderPlus's Wild windows, set *Lead* to Cute Charm for your lead's gender to see which encounters will be
  shiny.
- Cute Charm doesn't act on gifts, static legendaries or Pokémon without a gender.

Their IVs are whatever the encounter rolls, and their natures are limited to your TSV's list. For a specific nature and
IVs, use the RNG guides instead.
