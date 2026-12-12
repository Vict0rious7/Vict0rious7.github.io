---
description: Find your X, Y, Omega Ruby or Alpha Sapphire seed from revived fossils with PokeFinderPlus's Gen 6 Seed Finder (IVs), then time the next revival with PokeTimerPlus.
toc: true
written_for: PokeFinderPlus after 4.4.2-plus.3 (master, not released yet) and PokeTimerPlus 0.3.2
checked: 2026-12-12
---

In X, Y, Omega Ruby and Alpha Sapphire you read the game's seed from Pokémon you get right after booting, usually
fossils. PokeFinderPlus's **Gen 6 → Seed Finder (IVs)** does it in two steps. First, once per save, a **Full search**
over every seed finds your *base seed*. Then, on every boot, a **Quick search** finds that boot's seed in seconds. Each
guide tells you which fossils to revive and when.

Work out each Pokémon's IVs from its stats with the [IV Calculator](/pokeguideplus/iv-calculator/) (**IV Calculator**
button on each row). At level 20 ranges like 25–29 are normal: the Seed Finder takes them as they are.

## Settings {#settings}

**Game** (X / Y or Omega Ruby / Alpha Sapphire), **Pokemon** (the fossil you revive, Aerodactyl by default), then
**Full search** or **Quick search**.

## Full search: your base seed {#full-search}

Revive two fossils on one boot, each on a PokeTimerPlus beep, with no menu in between. Then fill in:

1. **Pokemon 1**: **Min IVs** and **Max IVs** (the IV Calculator fills both), **Frames** around the first revival.
2. **Pokemon 2**: its IVs, then **Frames** → **Gap after Pokemon 1**. Type the timer frames between your two beeps
   (for example 1200). The tool adds the frames the first revival uses and takes off what the revival scene loses
   (the row reads *Frame 1 + 1200 + 11 − 15 ± 5*). Keep **± 5**; widen it if nothing comes up.
3. **Search.** It goes through all 4 billion seeds, which takes a few minutes. The narrower the **Frames** of
   Pokémon 1, the faster it runs.

Several rows usually come up. Use the [filters](#filters) to keep the one that matches both Pokémon. Its **Seed** is
your base seed: write it down.

## Quick search: this boot's seed {#quick-search}

On each later boot, revive one fossil on a beep, read it, and fill in:

1. **Base seed**: the one from the Full search (PokeFinderPlus remembers it).
2. **Min IVs**, **Max IVs**, **Frames** around the revival.
3. **Search**. 18 hours of boot time take a few seconds.

The seed grows by one every millisecond, so **Time since base seed** tells rows apart. In the
[filters](#filters), type the time between the base seed's boot and this boot (h:mm:ss.zzz) and keep **± 1.5 s**.

## Filters {#filters}

The filters apply to the rows at once, with no new search: **Nature**, **Ability**, **Gender** and
**Characteristic** for each Pokémon, and **Time since base seed** in a Quick search. The characteristic narrows the
most. Click a column header to sort by it.

## Time the next revival {#timer}

After a Quick search, the **PokeTimerPlus** box gives the timer frame for a fossil you aim at in **Gen 6 → Static**
(Fossils, with this boot's seed):

1. Click the row of the Pokémon you just read.
2. **Revival Beep**: the PokeTimerPlus frame you revived it on (1800 by default).
3. **Path Cost**: the frames lost between the two revivals, from the revival scene and your menu path (162 by
   default, measured on a 2DS with a buttons-only path).
4. **Static Advance**: the advance you aim at in Static.

**Target Frame** is the PokeTimerPlus frame to revive the next fossil on. If you miss, the advance you hit tells you
how far off your **Path Cost** is.
