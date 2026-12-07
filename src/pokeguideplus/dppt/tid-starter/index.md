---
description: Choose your Trainer ID and Secret ID on a new game of Pokémon Diamond, Pearl or Platinum, then get a shiny starter, with PokeFinderPlus and PokeTimerPlus.
status: method-proven
facts:
  You need: A new game of Diamond, Pearl or Platinum, a DS, DS Lite, DSi, 3DS or 2DS
  Time: An evening for the IDs, another for the starter
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

In Gen 4 the RNG's seed is built from the console's **date and time** and the **delay**: how long the game ran before
you pressed A. Set the clock, start the game and press on time, and you choose the seed. On a new game, that seed
decides your Trainer ID and Secret ID, so you pick them before you even meet the professor.

## 1. Choose your IDs {#choose}

Your IDs decide which Pokémon can be shiny for you. Two common choices:

- **A Cute Charm ID**: a Trainer Shiny Value (TSV) that makes Cute Charm encounters shiny, again and again. The TSV
  you pick decides the natures you can get. See [Cute Charm shinies](/pokeguideplus/dppt/cute-charm/) and pick a TSV
  there.
- **IDs for one perfect target**: a starter (or another Pokémon) with the nature and IVs you want, made shiny by your
  IDs.

For a perfect target, find its personality value (PID) first:

1. **Gen 4 → Static**, **Searcher** tab, with any profile of your game.
2. *Category* Starters, your *Pokemon*. *Min Delay* 600 and *Max Delay* 1200, *Min Advance* 0 and *Max Advance* 5:
   the starter comes out a few advances after the seed (usually 0 in Diamond and Pearl, 4 in Platinum).
3. Filters: nature, IVs (30–31 where it matters), Hidden Power, ability. Leave *Shiny* on Any.
4. **Search**, pick a result, and note its **PID** and its **Seed**.

## 2. Find a seed for those IDs {#ids-seed}

**Gen 4 → IDs**, **Searcher** tab.

1. *Min Delay* **5600** or more (the new-game intro takes that long) and *Max Delay* about 6000. *Year*: the year
   you'll set on the console.
2. Filter by **TSV** (Cute Charm) or **PID** (perfect target: the IDs that make it shiny).
3. **Search** and pick a result. Note the **Seed**, **TID** and **SID**.

Then **Gen 4 Tools → Seed to Time**, tab **DPPt**: paste the seed, the *Year*, a *Second* you like (high seconds give
you time), **Generate**. Each row is a date and time with the delay to hit; pick one.

## 3. The ID attempt {#ids-attempt}

PokeTimerPlus: **DS**, RNG **DPPt Static**, **Played on** your console, *Target delay* and *Target second* from Seed
to Time. Leave the calibration at its default for now. The display shows **minutes before target**: you'll set the
console clock that many minutes earlier than the row's time.

1. In the console's settings, set the row's **date**. Then set the **time** minus those minutes, and confirm it at the
   same moment you press **Start** on PokeTimerPlus.
2. Go straight back to the menu and wait. On the first countdown's last beep, start the game.
3. Choose **New Game** and go through the intro as fast as you can, naming included. Wait on the last screen of the
   intro, before your room (the TV-like screen where your character appears), and press A on the last beep.
4. Open your Trainer Card: is the TID yours?

## 4. Which delay did you hit? {#ids-adjust}

**Gen 4 → IDs**, **Seed Finder** tab: *TID Obtained*, the *Date/Time* you aimed for, a delay range around your
target, **Find**. The delay next to your TID is the one you hit: type it in PokeTimerPlus's *Delay hit* and
**Update**.

- **Delays come in steps of 2** on most consoles. If you keep hitting odd when you need even (or the reverse), change
  the console's **year** by one, but keep the year in PokeFinderPlus as it was. Switching the keyboard between upper
  and lower case while naming also flips it.
- If you miss the **second**, change *Calibrated second* by one in the direction you missed.

When the TID and SID are right, save, and make a profile: **Gen 4 Tools → Profile Manager → New**: your game, your
TID and SID, and whether you have the National Pokédex.

## 5. The starter {#starter}

Play until you stand **in front of the briefcase** at Lake Verity's entrance, and save. Your starter target is the
seed you found in [step 1](#choose) (with a Cute Charm ID, search the Static Searcher again with *Shiny*
Star/Square instead).

1. Right-click the target in the Static Searcher → **Generate times for seed**. In Seed to Time, pick a row, then in
   **Calibration** set *Delay* ± 20, **Generate**: the table now lists the seeds around yours, which you'll use to read
   a miss.
2. PokeTimerPlus: *Target delay* and *Target second* from the row; check the minutes before target.
3. Set the clock and press **Start** at the same moment, start the game on the first countdown's last beep, and wait
   on the **Continue** screen.
4. Press A on the last beep, load, open the briefcase and pick your starter **quickly**: people walking nearby move
   the RNG if you dawdle.

## 6. Which seed did you hit? {#starter-adjust}

After the first battle (Starly in Diamond and Pearl, your rival in Platinum), open your starter's summary.

1. Static **Searcher** → [**IV Calculator**](/pokeguideplus/iv-calculator/): your game, the species, its stats, nature and **characteristic** (the
   line under the stats; it narrows the IVs a lot at level 5). PokeFinderPlus uses today's names: "Often dozes off" is
   *Takes plenty of siestas*, "Often scatters things" is *Nods off a lot*.
2. Back in the Searcher: add the nature, *Min Advance* 0, *Max Advance* 5, delays 100 to 200 around your target,
   **Search**, and sort by **Seed**.
3. Find one of the seeds from your Seed to Time list. Its delay goes in PokeTimerPlus's *Delay hit*, **Update**.

If you hit the right seed but a later advance, something moved the RNG while you walked to the bag: go faster. Once
the starter matches, it's shiny: your IDs and timing are right for every other Diamond, Pearl or Platinum guide.
