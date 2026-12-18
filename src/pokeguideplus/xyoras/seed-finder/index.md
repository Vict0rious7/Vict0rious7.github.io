---
description: Find your X, Y, Omega Ruby or Alpha Sapphire seed from revived fossils (or, in X and Y, wild catches) with PokeFinderPlus's Gen 6 Seed Finder (IVs), then time the next revival with PokeTimerPlus.
toc: true
written_for: the next PokeFinderPlus (after 4.4.2-plus.3) and PokeTimerPlus (after 0.3.2), not released yet
checked: 2026-12-16
---

*This Seed Finder and its timer come with the next releases: PokeFinderPlus after 4.4.2-plus.3, PokeTimerPlus after 0.3.2.*

In X, Y, Omega Ruby and Alpha Sapphire you read the game's seed from Pokémon you get right after booting, usually
fossils. PokeFinderPlus's **Gen 6 → Seed Finder (IVs)** does it in two steps. First, once per save, a **Full search**
over every seed finds your *base seed*. Then, on every boot, a **Quick search** finds that boot's seed in seconds. Each
guide tells you which fossils to revive and when.

Work out each Pokémon's IVs from its stats with the [IV Calculator](/pokeguideplus/iv-calculator/) (**IV Calculator**
button on each row; it opens on the fossil and level picked in the window). At level 20 ranges like 25–29 are normal: the Seed Finder takes them as they are.

## Settings {#settings}

**Game** (X / Y or Omega Ruby / Alpha Sapphire), **Pokemon** (the fossil you revive, Aerodactyl by default), then
**Full search** or **Quick search**. **Method** stays on **PokeTimerPlus beeps**: you type the beeps you revived on, and
the Seed Finder works out the frames. **Frames (old guides)** is for the older guides' frame windows.

## Boot on the beeps {#boot}

In PokeTimerPlus, pick **3DS → Full Search**. Its beeps are the same for the four games:

| Beep | Press |
|---|---|
| **1000** | A on the title screen |
| **2400** | the last A of the scientist's dialogue, first fossil |
| **3600** | the same, second fossil |

1. Save in front of the scientist who revives fossils, then close the game.
2. Press A on the game in the HOME Menu and **Start** in PokeTimerPlus at the same moment.
3. **X and Y:** press nothing until the first beep. **Omega Ruby and Alpha Sapphire:** press A once to skip the opening, then
   nothing until the first beep.
4. Press A on the title screen on the first beep. This press makes the seed and starts the RNG. An A pressed too early counts
   instead of it: close the game and start again.
5. Press **Continue** whenever you like: its timing changes nothing.
6. Talk to the scientist, wait on the last text box, and finish the dialogue on the beep. Don't nickname the Pokémon, and open no
   menu before the next revival.

The Seed Finder turns each beep into a range of frames for the game you picked (± 50).

## Full search: your base seed {#full-search}

[Boot on the beeps](#boot) and revive two fossils, on 2400 and 3600. Note the boot's **Start** time from PokeTimerPlus's 3DS
clock. Then fill in:

1. **Pokemon 1**: **Min IVs** and **Max IVs** (the IV Calculator fills both), and its **Beep**.
2. **Pokemon 2**: its IVs and its **Beep**. Keep **± 5**; widen it if nothing comes up.
3. **Search.** It goes through all 4 billion seeds in under 4 minutes on a recent Mac.

Several rows usually come up. Use the [filters](#filters) to keep the one that matches both Pokémon, select it, and
click **Set as Base Seed…**. Type that boot's **Start** (a pasted HH:MM:SS.mmm works) and its date. The Seed Finder
switches to the Quick search with that base seed, and remembers it.

## Quick search: this boot's seed {#quick-search}

On each later boot, [boot on the beeps](#boot) again, note its Start, revive one fossil on 2400, read it, and fill in:

1. **This Start**: the date and the Start of this boot. **Base seed** and **Base Start** are already there.
2. **Min IVs**, **Max IVs**. The **Beep** is the same as Beep 1.
3. **Search**. It takes about a second.

The seed grows by one every millisecond after the base seed's boot. The two Starts give **Time since base seed**, with
**± 1.5 s** in the [filters](#filters), across midnight and other days too. **Search up to** is only a fallback,
from the old method: it shows when a Start is missing (an old base seed, or a boot whose Start you didn't note). Type
the time into the filter yourself; the search then covers that many hours of boot time.

## Quick search from wild Pokémon (X and Y) {#from-wild}

Away from the fossil lab, **Gen 6 → Seed Finder (Save)** with **Mode** on **Base Seed** finds a boot's seed from the
wild Pokémon you catch. It uses the same base seed as the Seed Finder (IVs) (the one you set with **Set as Base
Seed…**), so a save only needs its Full search once.

1. **Base Seed** and **Base Start** are already there. Fill in **This Start**: this boot's date and Start.
2. **Pokemon 1**: the species, its **Level**, its six stats and **Nature** (the IVs are worked out from them), then
   **Ability** and **Gender** if you know them. **Advance** is the advance you think you caught it on, with **Advance ±**
   around it; each guide tells you what to type.
3. Tick **Pokemon 2** for a second catch on the same boot, with **After Pokemon 1**: how many advances later it came.
   One Pokémon can leave a few rows; two almost always leave one. **Expected Matches** tells you before you search.
4. **Clock Min** and **Clock Max** (−200 and 600 ms by default) are how far the boot's seed may land from what the two
   Starts give. Widen them if nothing comes up.

With the seed known, the [Field TinyMT](/pokeguideplus/xyoras/field-tinymt/) window reads the field RNG and picks the species too.

## Filters {#filters}

The filters apply to the rows at once, with no new search: **Nature**, **Ability**, **Gender** and
**Characteristic** for each Pokémon, and **Time since base seed** in a Quick search. The IV Calculator fills that
Pokémon's **Nature** and **Characteristic** for you; pick **Ability** and **Gender**. The characteristic narrows the
most. Click a column header to sort by it.

## Time the next revival {#timer}

After a Quick search, the **PokeTimerPlus** box gives the timer frame for a fossil you aim at in **Gen 6 → Static**
(Fossils, with this boot's seed):

1. Click the row of the Pokémon you just read. Its beep is the Quick search's **Beep**.
2. **Path Cost**: the frames lost between the two revivals, from the revival scene and your menu path (162 by
   default, measured in X on a 2DS with a buttons-only path; Omega Ruby and Alpha Sapphire aren't measured yet).
3. **Static Advance**: the advance you aim at in Static.

**Target Frame** is the PokeTimerPlus frame to revive the next fossil on. If you miss, the advance you hit tells you
how far off your **Path Cost** is.
