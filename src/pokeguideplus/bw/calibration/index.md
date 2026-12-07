---
description: Calibrate your cartridge and DS for Gen 5 RNG manipulation (VCount, Timer0, GxStat, VFrame) with the save needle, Unova Link needle or IVs, using PokeFinderPlus's Profile Calibrator and PokeTimerPlus.
status: method-proven
facts:
  You need: Black, White, Black 2 or White 2 with any save, the console you'll play on and its MAC address
  Time: An evening (20 to 40 short attempts)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

Calibration finds the values your cartridge and console add to every seed (see the
[introduction](/pokeguideplus/bw/introduction/#seed)). You start the game at a known second, read something the RNG
decides, and PokeFinderPlus works out which values produce it. A few dozen attempts also show which **Timer0** you get
most often: that's the one you'll aim for.

## Which method {#method}

| Method | Games | What you read |
|---|---|---|
| **Save needle** | Black, White (also works in Black 2 and White 2) | Where the needle of the save clock starts, 8 saves in a row |
| **Unova Link needle** | Black 2, White 2 | The same needle, on the Unova Link connection screen: faster |
| **IVs** | All four | The IVs of a wild Pokémon you catch. Slower; use it if the needle methods give nothing |

## 1. Prepare {#prepare}

- **MAC address**: on a DS or DS Lite, in the game's Wi-Fi settings; on a DSi or 3DS, in the console's internet
  settings. Leading zeros are dropped in PokeFinderPlus.
- Save the game somewhere **quiet**: your room is ideal. People walking around would move the RNG.
- Black and White, after the 7th gym: if **Tornadus or Thundurus is roaming**, it moves the RNG at boot and the needle
  method can't work. Defeat or catch it first, or use the IV method.
- IV method: save in high-level grass (the dark grass of Giant Chasm's crater in Black and White, of Route 1 in Black 2
  and White 2), with Sweet Scent or Honey, Poké Balls (a Master Ball is best) and a few Rare Candies.

## 2. Set up the tools {#setup}

PokeTimerPlus: **DS**, RNG **BW / B2W2**, *Mode* **Standard**, **Played on** your console.

| Console | *Target second* | *Calibration (all Gen 5)* |
|---|---|---|
| DS, DS Lite, DSi | 20 | −95 |
| 3DS, 2DS (all models) | 40 | −424 |

These leave you time to get back to the menu after setting the clock. The 3DS family boots slower and less steadily, so
it may miss by a second now and then; a DS, DS Lite or DSi is steadier.

PokeFinderPlus: **Gen 5 Tools → Profile Calibrator**.

1. Right side: *Version*, *Language*, *DS Type*, *MAC Address*. Black 2 / White 2: tick **Memory Link** if this save
   has used it (the Unova Link menu then shows a Memory List).
2. *Seconds*: **Min** your target second − 5, **Max** + 5 (15 to 25 on DS, 35 to 45 on 3DS). Leave the rest as it is.
3. Left side: **Needle Search** with **Saving** or **Unova Link**, or **IV Search**; and the *Date* and time you'll set
   on the console.

## 3. One attempt {#attempt}

1. On the console, set the date. Set the time and confirm it at the same moment you press **Start** on PokeTimerPlus.
2. Go back to the console's menu (on a DS or DS Lite: switch off and on).
3. Start the game on the last beep. Press nothing until the star appears on the top screen.
4. Load your save; turn the C-Gear **off** when asked.
5. Read the RNG:
    - **Save needle**: save the game and note where the needle of the small clock **starts**. Click that direction in
      the Calibrator. Save again, 8 times in all.
    - **Unova Link needle**: Unova Link → Key System → Send and Receive Keys. Note where the needle starts, cancel,
      start again: 8 needles.
    - **IVs**: Sweet Scent or Honey, catch the Pokémon, and enter it in the [IV Calculator](/pokeguideplus/iv-calculator/).
6. **Search.** You want exactly **one** result. Several: read a 9th needle and search again. None: check the date,
   time, MAC, version, language and console type, and try again.

The result shows the **second** you hit. If it isn't your target second, type it in PokeTimerPlus's *Second hit* and
**Update**. On a 3DS, missing by one now and then is normal: note the seconds you hit and correct by the average at
the end, rather than after every attempt.

## 4. Repeat, then make your profile {#profile}

Do **20 to 30 attempts on a DS or DS Lite, 30 to 40 on a DSi or 3DS**, moving the time forward a minute each attempt
(in the Calibrator and on the console). Note the Timer0 of each.

- Black and White give two neighbouring Timer0 values; Black 2 and White 2 usually six to eight, one or two more
  common. On a DSi or 3DS, Black 2 and White 2 can also spread over 10 to 20 values with none more common: if that
  happens, another console (even the same model) may calibrate better.
- Rarely, two VCounts show up, each tied to some Timer0 values. Note which goes with which.

Right-click your last result → **Create profile**. Set *Timer0 Min* and *Timer0 Max* to your **most common** Timer0
(and its VCount), name the profile, and add your TID and SID if you know them.

*Keypresses* are the numbers of buttons you may be asked to hold at boot. Untick 6, 7 and 8: holding that many is
hardly possible, and the searches get faster. Tick **Skip L/R** if a shoulder button is broken. Tick **Shiny Charm**
(Black 2 / White 2) if you have it.
