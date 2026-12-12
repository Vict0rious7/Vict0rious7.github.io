---
description: "One attempt at the shiny GS Ball Celebi in Crystal VC, press by press, timed from the Virtual Console reset with PokeTimerPlus."
toc: true
written_for: PokeTimerPlus 0.3.2
checked: 2026-12-12
---

Each attempt starts from the Virtual Console's **Reset** and ends when you've read Celebi's stats on its summary. PokeTimerPlus
counts down to five presses, one per row of the phases table.

## 1. Start the attempt {#start}

1. In the game, open the **Pokégear** and watch the clock.
2. Set the window's **In-Game Time** to the next minute: the minute you'll reset in. Check the Next box and press
   **Send** (with Auto Send ticked, PokeTimerPlus already has it).
3. Follow the Pokégear's seconds with PokeTimerPlus's clock (0.3.2 or later): in **3DS clock / PokeGear clock (VC
   Crystal)**, under the timer, type the time the Pokégear shows and press **Minute changed** when its minute changes.
   The clock then shows the in-game time to the tenth of a second. It keeps running between attempts, so once a night
   is enough. (With an older PokeTimerPlus, start a **stopwatch** when the Pokégear minute changes; a phone is fine.)
4. A few seconds before the **Reset (s)** second from the Next box, **tap the bottom screen** to open the Virtual
   Console menu and choose **Reset**. Stop at the confirmation. (It's not the HOME menu, and not a button combo.)
5. Click PokeTimerPlus so it's the window in front. When the clock reaches the **Reset (s)** second, press **A on the
   3DS and Space on the computer together**: A confirms the reset, Space starts the timer.
6. **Don't let go of A.** Keep holding it through the whole intro, until the main menu with **CONTINUE** shows.

Being a second off is fine. If you miss the minute, set the In-Game Time to the next one and wait again. Under the
clock, **Start** shows the in-game time you reset at: check that its minute is the **In-Game Time** you set.

## 2. The presses {#presses}

| Countdown | Press | How exact |
|---|---|---|
| — | **Hold A** from the reset until the **CONTINUE** menu shows, then release it | Hold without a break: it skips the intro the same way every time |
| 1 | **A on CONTINUE**, about a second after the menu shows | Easy: it accepts a short window around the beep |
| 2 | **A on the player info box**, held through the map load until the shrine's text starts | Exact frame. Missing it by one is normal: the window expects it |
| — | **Hold B**: press it before you release A, and keep it held to the end | — |
| — | Text boxes 1 to 5 | Free: tap A, mash if you like, but **stop and wait** at "…GS BALL would fit inside it." (that box in your game's language) |
| 3 | A on that box, the **6th prompt** | Exact frame |
| 4 | **YES** | Exact frame |
| 5 | The **final A** | Exact frame |

**YES comes about 2 seconds after the 6th prompt**, so set PokeTimerPlus to **4 beeps per target**, or fewer
([Setup](../setup/#beeps)).

Press on the last beep of each countdown, not after it: calibration absorbs your own lag as long as it's the same every time. See
[Timers and calibration](/pokeguideplus/timers-and-calibration/#beeps) for the beep settings.

## 3. Read Celebi {#read}

Catch Celebi and open its **summary**: level 30. Type its six stats (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed) in
the window's **Attempt** box.

Click **Add**. The attempt is saved with the In-Game Time you set, so leave it on the minute you reset in (the
**Start** time under PokeTimerPlus's clock reminds you which one it was).

Then reset without saving. The next attempt starts from the Pokégear again.
