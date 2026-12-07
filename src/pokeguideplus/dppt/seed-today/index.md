---
description: Hit a Gen 4 RNG target in Diamond, Pearl, Platinum, HeartGold or SoulSilver without changing the console clock, by picking a seed you can still reach today with PokeFinderPlus's Seed to Time.
status: method-proven
facts:
  You need: A target search done in PokeFinderPlus (Static or Wild), a console clock set to the real time
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

The usual Gen 4 method sets the console clock to whatever date and time gives your seed. That has costs: the
Pokémon's **met date** is not the real day you caught it, and changing the clock locks the game's daily events
(swarms, the Trophy Garden, berries…) for 24 hours.

Every Gen 4 seed is a date, an hour, a minute + second sum and a delay. Some of the seeds your search returns can be
reached **today, at the current or a later hour**, just by waiting for the right minute. PokeFinderPlus picks them for
you.

## 1. Collect candidate seeds {#search}

Search your target as usual (Static or Wild **Searcher**, [static guide](/pokeguideplus/dppt/static/#target)), with
loose filters: the more seeds, the more chances one fits today. Select the result rows and copy them (Ctrl+C or
Cmd+C).

## 2. Pick today's seed {#pick}

**Gen 4 Tools → Seed to Time**, your game's tab (DPPt or HGSS).

1. Tick **Today** and paste the rows (one per line; only the first value of each line is read).
2. *Any*, *Even* or *Odd*: keep *Any*, or choose the delay parity your console hits.
3. **Generate.** PokeFinderPlus reads the computer's clock and picks the best seed: the earliest hour first, then the
   one with the most minutes left to try, then the shortest delay. The line under it gives the seed, its number of
   tries, the delay and the time window; the table lists every remaining time.

"No seed can be hit today": search with looser filters, or try again in the next hour.

## 3. The attempt {#attempt}

PokeTimerPlus: **DS**, your game's RNG (for example **DPPt Static**), *Target delay* and *Target second* from the row
you'll try. Note the minutes before target.

Instead of setting the clock, you **wait for it**:

1. On the console's menu, watch the clock. When it turns to the row's minute **minus the minutes before target**,
   press **Start** on PokeTimerPlus.
2. From there it's the usual attempt: start the game on the first countdown's last beep, press A on the Continue
   screen on the last beep, and go on as your guide says.

Each minute in the table is one try. Missed? Calibrate as usual (Calibrate in Seed to Time, *Delay hit* in
PokeTimerPlus) and take the next minute.

The console clock and the computer's must agree to the minute. A console clock that runs a few seconds off only moves
the second you hit: correct it with *Calibrated second*.
