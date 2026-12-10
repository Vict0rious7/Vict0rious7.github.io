---
description: "Open PokeFinderPlus's Celebi window, enter your language, roaming beasts and timer, and connect PokeTimerPlus for the Crystal VC Celebi hunt."
toc: true
written_for: PokeFinderPlus 4.4.2-plus.3 and PokeTimerPlus 0.3.0
checked: 2026-12-07
---

## 1. Open both apps {#open}

1. Open **PokeTimerPlus**. You don't need to pick anything: PokeFinderPlus switches it to **3DS → Crystal VC Celebi**
   and fills in the phases.
2. Open **PokeFinderPlus** → **Gen 2** → **Celebi (Crystal VC)**.

## 2. RNG Info {#rng-info}

| Field | What to enter |
|---|---|
| Language | Your game's language |
| Roaming | The beasts still roaming: *Raikou and Entei*, *Entei*, *Raikou* or *None* |
| Timer (ms) | Leave **1516** the first time. On a later night, start from your last hunt's *Timer* |

These three lock once the night has an attempt. **New** starts a new night (the last one stays saved on your computer).

The window remembers the night: close it and reopen it, and your attempts are still there.

## 3. The Next box {#next}

The **Next** box is the next attempt:

| Field | Meaning |
|---|---|
| In-Game Time | The Pokégear minute you'll reset in. You set it before each attempt |
| Step | *Calibration*, *Plan 1* or *Plan 2* for an attempt; *Wait*, *Re-save*, *Recalibrate*, *Night Over* otherwise |
| Reset (s) | When to confirm the VC reset: this many seconds after the Pokégear minute changes |
| Timer (ms) | The calibration PokeTimerPlus uses for this attempt |

Below it, the five **phases** of the attempt: which press, its phase length and the frame it lands on.

**Send** puts the phases (in frames) and the timer into PokeTimerPlus and brings it to the front. Tick **Auto Send** to have
them sent whenever they change, without switching windows. If PokeTimerPlus is closed or running a timer, Send says so
and copies the details to the clipboard.

## 4. Fewer beeps {#beeps}

In PokeTimerPlus, open **Settings…** and set **Beeps per target** to **4**. The 6th prompt and YES are only about 2
seconds apart: with the default 6 beeps, the countdown to YES starts as you press the 6th prompt, and it's hard to tell
which beep is which. If it still feels rushed, try 3 or 2.

Choose before you calibrate, and keep the same number for the whole night.
