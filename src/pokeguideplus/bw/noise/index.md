---
description: What moves the RNG on its own in Pokémon Black, White, Black 2 and White 2 - people who walk or turn at random, a later date than your save, weather - how many advances to allow for, and how to clear weather.
toc: true
checked: 2026-12-30
---

"Noise" is anything that moves the RNG without you: mostly people walking around, weather, and
[loading on a later date than your save](#new-day). It shifts the advance
you land on, especially for Sweet Scent and Honey.

## Which people move the RNG {#people}

| Kind | Moves the RNG? |
|---|---|
| Standing still (turns only when you talk to them) | No |
| Following a fixed pattern (the dancing children in Icirrus City) | No |
| **Turning at random**, or **walking at random** inside an area | **Yes**, even when nothing visibly changes and even off screen |

Whether a walker is active depends on **loading zones**, not on the screen: in many places, saving in the right spot
leaves some or all of them unloaded. If you move out of such a spot during an attempt, step back in and open any
submenu to unload them again.

Beating a walker who is a Trainer stops them until you change maps.

## How many advances to allow for {#allowance}

Most likely number of extra advances, by number of walkers loaded, with fast inputs. Stop that many advances (plus the
usual 1) before your target.

| Action | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|
| Loading into the game | 2 | 4 | 6 | 8 | 12 | 14 | 18 |
| Sweet Scent | 2 | 6 | 10 | 16 | 22 | 24 | 36 |
| Honey | 2 | 4 | 10 | 12 | 16 | 18 | 26 |
| Closing the party (X) or menu, before a static or an egg | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

So with 4 walkers and Sweet Scent, stop 17 advances before your target. **Honey** has a shorter animation than Sweet
Scent: prefer it where people walk around. Close the party directly with X rather than backing out through the menu:
it's a little faster.

## When you miss anyway {#reposition}

The walkers' moves depend on the RNG state and on **where they were when you last saved**. Trying again from the same
save tends to give the same miss. Instead:

1. **Reposition them**: load normally, stand still 5 to 10 seconds, save. Then try the most likely allowance again.
2. Or let them move a little longer each attempt (one second more each time) before you open the menu, and reposition
   after a few tries.
3. Or try the two or three most likely allowances, then reposition.

Catching what you got and correcting by the difference works poorly here: the walkers' moves change with the advance
you stop on.

## Loading on a later date than your save {#new-day}

If the console's date is **later than the date of your last save**, the game uses **1 advance** while it loads. It's
the same one advance after 1 day or 3 years.

| Console's date when you load | Extra advances |
|---|---|
| Same day as your last save (any hour) | 0 |
| An earlier day | 0 |
| A later day | **1** |

Resetting doesn't clear it: until you save again, every load on a later date uses that advance. This matters most when
you aim for the first advance with Sweet Scent or a static Pokémon, without checking with Chatot. Two ways to deal with it:

- **Save on the target's date first**: set the console to that date, load, save, then do your attempts. You start on
  advance 0.
- Or keep your save and search with *Initial Advances* **1** more than usual, with only dates later than your save.

With Chatot, the first cry is simply one row lower: read the pitches as usual.

*Measured in an emulator in all four games, and confirmed on a console in Black: a shiny Timburr on advance 1.*

## Weather {#weather}

Rain, snow, hail and sandstorm move the RNG very fast, and any weather blocks Sweet Scent and Honey.

To clear rain, snow or hail (and the fog of Routes 14 and 15, and Reversal Mountain's sandstorm in Black 2 and White 2):
set the console to a date without weather, change maps once (enter a building), then save where you'll do the RNG. The
weather only returns after you change maps or finish a battle. On Routes 14 and 15, the console's birthday also clears
the fog.

Dates with no weather anywhere: **January 2 and 17, February 15 and 16, March 16, July 2, 16 and 18, August 26,
September 9 and 16, October 14 and 25, November 2 and 16, December 26**.

The fog of Giant Chasm and the sandstorm of Route 4 and the Desert Resort are permanent in Black 2 and White 2 (Route 4
in Black 2 excepted). In Black and White, a glitch clears them: save, set the date one month later, battle a wild
Pokémon (defeat it, flee or catch it), and save again once the battle has ended the weather.
