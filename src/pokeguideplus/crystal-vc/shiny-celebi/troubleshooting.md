---
description: "Fix the usual problems of the Crystal VC shiny Celebi hunt: saving by mistake, wrong minute, mistyped stats, PokeTimerPlus not receiving, repeated recalibration."
toc: true
written_for: the PokeFinderPlus release with built-in Celebi tables (after 4.4.2-plus.2) and PokeTimerPlus 0.2.0
checked: 2026-12-07
---

## Mistakes that cost the night {#costly}

- **Saving after an attempt.** The hunt's predictions are for the save you made at the shrine. If you saved with
  Celebi caught, the event is gone; if you saved some other way, start again from [Prepare your save](../prepare/) and
  a new night.
- **Changing the 3DS clock**, or loading a restore point.
- **The wrong options or roaming beasts.** Check them against [Prepare your save](../prepare/#options) and the window's
  *Roaming*.

## Messages {#messages}

| Message | What to do |
|---|---|
| No Celebi tables were found | Reinstall PokeFinderPlus: the tables come with it |
| No Celebi has these stats | A stat is mistyped: no level-30 Celebi has them. Read the summary again |
| Left Out (Note) | The stats fit no prediction. Check them; if one was wrong, **Undo** and add it again |
| Not Sent | PokeTimerPlus is closed or running a timer. Open it or stop the timer, then **Send**. The phases are also on the clipboard |

## The wrong minute {#minute}

An attempt is counted for the **In-Game Time** shown when you click **Add**. Each attempt needs a later minute than the
one before: if you forgot to set it, the window asks for it. If you added an attempt at the wrong minute, **Undo**, set
the minute you reset in, and add it again.

## Steady late presses {#late}

If you're always a frame late (or early) on the same press, often **YES**, the window can't tell it from a timer
error: it moves your timer back and forth, or keeps asking to recalibrate. If it asks to recalibrate twice in a night,
practise the last three presses on the beeps before the next night.

## Report a problem {#report}

Open an issue on the [PokeFinderPlus GitHub page](https://github.com/Vict0rious7/PokeFinderPlus/issues) with your
language, roaming beasts and the night's table (a screenshot is enough).
