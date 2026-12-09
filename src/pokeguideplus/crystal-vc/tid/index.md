---
description: "Choose your Trainer ID on a new game of Pokémon Crystal on the 3DS Virtual Console, with PokeFinderPlus's Gen 2 IDs window and PokeTimerPlus. One or two timed presses from the VC reset."
status: method-proven
facts:
  You need: Crystal on the 3DS Virtual Console (any language), a computer next to the 3DS, with sound
  Time: A few minutes per try, plus about 2½ minutes to read the ID
toc: true
written_for: the PokeFinderPlus release after 4.4.2-plus.2 (Gen 2 → IDs) and PokeTimerPlus 0.2.0
checked: 2026-12-07
---

In Crystal, the [Trainer ID](/pokeguideplus/glossary/#tid-sid) of a new game depends on two presses only: the press that
skips the intro, and **NEW GAME**. The clock, your old save and your options change nothing. PokeFinderPlus has a table
of every ID in every language, so you can choose any of the 65,536. Crystal's Secret ID is hidden and plays no part:
shininess comes from the [DVs](/pokeguideplus/glossary/#dvs).

!!! warning "NEW GAME changes your old save"
    Choosing **NEW GAME** writes to the save at once, even if you never save the new game. The PC box selected in your
    old game is **emptied**, all **mail** (held and in the PC mailbox) is deleted, and if you haven't picked up the
    GS Ball in Goldenrod yet, that event is lost until you enter the Hall of Fame again. To keep your old game, switch
    its PC to an empty box first (changing box saves the game) and take off any mail.

!!! note "Which PokeFinderPlus"
    The IDs window comes with the PokeFinderPlus release after 4.4.2-plus.2. Until then it is only in builds of the
    `master` branch.

## 1. Find a plan {#plan}

1. In **PokeFinderPlus** → **Gen 2** → **IDs**, pick your game's language.
2. In the **Searcher**, type the ID you want in **TID** (several work: `12345, 54321`). **Max Time** is how long you're
   willing to wait between the reset and NEW GAME, up to 60 minutes. Click **Search**.
3. Plans come easiest first:

| Type | First press | What you time |
|---|---|---|
| Hold A | Hold A from the reset until the main menu | NEW GAME only |
| Window | Press and hold A anywhere in the frames shown (a third of a second to a second) | NEW GAME; the first press is loose |
| Narrow Window | The same, in a 20-frame window | NEW GAME, and a tighter first press |
| Exact Frame | Press and hold A on that exact frame, during the GAME FREAK logo | Two exact presses |

**NEW GAME** shows the four frames that give the ID, such as `786-789`: aim at the **second** one (787). **Time** is
that frame in seconds after the reset. Click a column to sort by it.

Pick the easiest plan whose time you're willing to wait. A Hold A or Window plan is one precise press.

## 2. Set up PokeTimerPlus {#timer}

1. **3DS** tab. **Played on**: *Custom frame rate*, **59.8312** fps (the Virtual Console's Game Boy Color rate).
2. RNG: **Custom**. Set the phases, unit **Advances**:

| Plan | Phase 1 | Phase 2 |
|---|---|---|
| Hold A | The NEW GAME frame (787) | None |
| Window, Narrow Window | The middle of the window | NEW GAME frame − phase 1 |
| Exact Frame | That frame | NEW GAME frame − phase 1 |

3. **Calibration (ms)** on phase 1: start with **1516**. If you've done the
   [Celebi hunt](/pokeguideplus/crystal-vc/shiny-celebi/), use your Celebi timer instead: it's the same delay. Phase 2:
   0.

The beeps count down to the end of each phase: press on the last one. See
[Timers and calibration](/pokeguideplus/timers-and-calibration/) for the beep settings.

## 3. The attempt {#attempt}

1. Open the HOME menu → **Reset** and confirm. **Start PokeTimerPlus on the confirm.**
2. The first press:
    - **Hold A** plan: hold A at once, and keep holding until the main menu (CONTINUE / NEW GAME) shows.
    - **Window** and **Exact Frame** plans: touch nothing after the reset. On phase 1's last beep, press A and hold it
      until the main menu shows.
3. Release A. If you have a save, press **Down** to NEW GAME (when doesn't matter).
4. On the last beep, press **A on NEW GAME** and hold it a moment: the menu reads the buttons only every 4 frames, so a
   quick tap can be missed.
5. Go through Professor Oak's talk and name yourself. Open the trainer card (**START** → your name) to read the ID.

Don't save until you have the ID you want: reset and try again. Apart from the warning at the top, your old game is
only overwritten once you save the new one.

## 4. After a miss {#miss}

In the **Frame Finder**, next to the Searcher:

1. **TID Obtained**: the ID you got. **First Press**: your plan's first-press frame (0 for a Hold A plan).
   **NEW GAME**: the frame you aimed at. Click **Find**.
2. The first row is the nearest explanation. **First Offset** and **NEW GAME Offset** say how many frames late (+) or
   early (−) each press was.

What to change:

- **The same NEW GAME offset twice in a row** (say +2, then +2): your timer is off. In PokeTimerPlus, type phase 1 +
  that offset in phase 1's **Hit** (787 + 2 = 789) and press **Update**.
- **A different offset each time:** that's the press. Keep the calibration and try again.
- **An Exact Frame plan with a First Offset:** you pressed A off the frame. If it's the same on two tries, correct phase
  1 the same way.
