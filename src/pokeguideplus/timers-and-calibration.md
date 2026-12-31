---
description: How to set up PokeTimerPlus for Pokémon RNG on GBA and DS games, start the timer, press on the beeps, and correct your calibration after a miss.
toc: true
written_for: PokeTimerPlus 0.3.2 (0.2.0 where it differs)
checked: 2026-12-12
---

Every guide on this site uses [PokeTimerPlus](/poketimerplus/) to time the final press. This page covers what is the
same in every game; each guide tells you which timer to pick and what to type.

## Pick the right timer {#pick}

1. Open the tab of the console the **game** is made for: **GB / GBA** for Gen 3, **DS** for Gen 4 and 5.
2. Choose the **RNG** for your manipulation (for example *RSE Static*, *FRLG Wild*, *DPPt Static*, *BW / B2W2*).
   Each RNG keeps its own calibration, because each kind of encounter has its own delay.
3. Under **Played on**, choose what you actually play on. A GBA game runs slightly slower on a DS or DS Lite (slot 2)
   than on a GBA, and a wrong choice makes long timers drift.

Crystal on the 3DS Virtual Console is the exception: PokeFinderPlus's Celebi window sets PokeTimerPlus to
**3DS → Crystal VC Celebi** and fills in the phases itself ([shiny Celebi guide](/pokeguideplus/crystal-vc/shiny-celebi/setup/)).

## The fields {#fields}

| RNG | What you type | Calibration fields | After a miss |
|---|---|---|---|
| RSE Static, RSE Wild, RSE Fishing | *Target frame* (the advance) | *Calibration* (ms) | *Frame hit* |
| FRLG Static, FRLG Wild | *Seed time* (ms) and *Target advance*, both from PokeFinderPlus | *Calibration* (ms) for the seed, *Calibration (advances)* for the advance | *Hit* for each |
| DPPt / HGSS Static and Wild | *Target delay*, *Target second* | *Calibrated delay*, *Calibrated second* | *Delay hit* |
| BW / B2W2 | *Mode*, *Target delay*, *Target second*, *Target advances* | *Calibration (all Gen 5)*, *Entralink calibration*, *Frame calibration* | *Delay hit*, *Second hit*, *Advances hit* |

### The pre-timer {#pre-timer}

The guides start the timer **as you reset**: hold **Start + Select + B** on the console, then press **A** (the reset) and
PokeTimerPlus's **Start** (Space) together.

If you'd rather have both hands on the console, turn on **Settings → Pre-timer** (**off by default**; 5000 ms is common).
It adds a short countdown before the real one: press **Start**, then reset on its last beep. It applies to every timer
except XY TID.

Targets and calibrations count from the reset either way, so they stay the same when you turn it on or off.

*PokeTimerPlus 0.2.0 has no such setting: its RSE timers have a* Pre-timer *field instead. Set it to 0 to follow the guides.*

## One attempt {#attempt}

1. Type the target, check the calibration, and press **Start** (or Space).
2. Do what the guide says at that same moment (usually: reset the game).
3. Get into position (a text box, a menu, facing the Pokémon) and wait.
4. Press on the **last beep** of the countdown. The beeps before it are there to give you the rhythm.

## Correcting the timer {#correct}

1. Find which advance (or delay, or seed) you actually hit, with PokeFinderPlus. Each guide shows how.
2. Type it in the *hit* field and press **Update**. PokeTimerPlus moves the calibration by the difference.
3. Try again with the new calibration.

When you land within one advance of the target, stop adjusting: one advance is about 17 ms, inside anyone's
reaction spread. If you keep landing one early, then one late, around the target, adjust anyway: breaking the pattern
often helps.

**Save to profile** keeps the calibration of that RNG for next time, so your next target of the same kind starts
close.

## Starting values {#starting-values}

Your first attempt lands closer if you don't start from the app's defaults. These are the calibrations saved in the
author's own PokeTimerPlus, after calibrating on retail consoles:

| RNG | Type this | App default |
|---|---|---|
| RSE Static | *Calibration* **-1710** | 0 |
| RSE Wild (Sweet Scent) | *Calibration* **-4440** | 0 |
| FRLG Static | *Calibration* **-100**, *Calibration (advances)* **-398** | 0, 0 |
| FRLG Wild (Sweet Scent) | *Calibration* **-100**, *Calibration (advances)* **-158** | 0, 0 |
| DPPt Static | *Calibrated delay* **578** | 500 |
| HGSS Static | *Calibrated delay* **488** | 500 |
| HGSS Wild | *Calibrated delay* **647** | 500 |

Keep *Calibrated second* at 14. For **BW / B2W2**, start from the
[calibration guide](/pokeguideplus/bw/calibration/#setup); for X and Y's Trainer ID, from
[its own guide](/pokeguideplus/xyoras/xy-tid-sid/).

They're only a starting point: your console, your screen and your hands change them, and in Gen 3 **each encounter has
its own delay**, so a static can still be off by a hundred advances or more on the first try. Correct them after each
miss as above.

## Continuous targets (Custom) {#continuous}

The **Custom** timer on every tab has a **Continuous** mode: the clock starts at the reset and keeps running, and the
beeps end on each target you type (in frames or ms).

- **PokeTimerPlus 0.3.2 and later:** type the targets before **Start** (Enter after each). They stay for every start,
  so a soft reset doesn't mean typing them again, and **Save to profile** keeps them for next time. Targets typed while
  it runs count for that run only.
- **Earlier versions:** targets can only be typed while it runs.

### Stretch taps {#stretch-taps}

*With the next PokeTimerPlus, after 0.3.2.* For PokeFinderPlus's [Field TinyMT](/pokeguideplus/xyoras/field-tinymt/) (X and Y):
while a **3DS** continuous timer runs, **Space** notes the moment of each stretch of your character, and the **Targets** box
counts them (**Clear taps** forgets them). Space doesn't stop that timer: use **Stop** or Ctrl+Return. PokeFinderPlus reads the
taps (**Get Taps**) and sends its plan back as targets (**Send**).

## The 3DS clock {#clock}

PokeTimerPlus 0.3.2 and later show a clock on the **3DS** tab, under the timer: **3DS clock / PokeGear clock (VC
Crystal)**. It replaces a stopwatch when a method needs the console's (or Crystal's Pokégear's) seconds.

1. Type the time the clock shows (hours and minutes).
2. Press **Minute changed** at the moment its minute changes. It now shows that time to the tenth of a second, apart
   from any timer.
3. Each **Start** writes the time of the reset under it, to the millisecond (after the pre-timer, if it's on).

It's as exact as your press on **Minute changed**: a few tenths of a second.

## The DS clock and a list of targets (Gen 5) {#ds-clock}

*With the next PokeTimerPlus (after 0.3.2) and the next PokeFinderPlus (after 4.4.2-plus.3).* PokeTimerPlus can follow your
DS's clock and aim at the next target of your search by itself. After a miss you go straight to the next one, without
waiting for a new minute.

1. In PokeTimerPlus, open **DS → BW / B2W2**. In the **DS clock** box, check the date, type the time your DS shows, and press
   **Minute changed** at the moment its minute changes. Once per session is enough; set it again if it drifts.
2. In PokeFinderPlus's Gen 5 **Wild** or **Static** Searcher, search the DS's date. Right-click the results and choose
   **Send All to PokeTimerPlus**, or select some rows and choose **Send Selected to PokeTimerPlus**.
3. PokeTimerPlus shows the next target with its time, buttons, advance and Timer0. Be at the DS menu, press **Start**
   (Space) whenever you're ready, and start the game on the last beep, holding the buttons shown.
4. Missed? Go back to the DS menu and press Space again: the next target is already there.

- **Skip** passes over a target you don't want. While the timer runs, stop it first.
- A target that is too close is passed over: **Settings → Minimum length** sets how close.
- *Second hit* and **Update** correct the calibration from the last target you aimed at.
- The [pre-timer](#pre-timer) isn't used: the beeps follow the DS clock, whenever you press Space.
- **Clear list** goes back to a typed *Target second*, which works without the clock.

## Beeps {#beeps}

In **Settings**: the number of beeps per target, the interval between them, the sound, the output device and an
optional screen flash. Use the same settings for every attempt: changing the rhythm changes where you press.
