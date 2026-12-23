---
description: Shiny Tornadus in Pokémon Black and shiny Thundurus in Pokémon White by RNG manipulation - defeat the first one, then make it come back shiny at the Hall of Fame - with Chatot, PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A [calibrated](/pokeguideplus/bw/calibration/) profile with your [TID and SID](/pokeguideplus/bw/tid-sid/), a team that beats the Pokémon League (levels 71 to 77 in the rematch), a Chatot with a recorded Chatter, a Master Ball
  Time: About an hour per try, mostly the League
toc: true
written_for: PokeFinderPlus 4.4.2-plus.3 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

**Tornadus** (Black) and **Thundurus** (White) roam Unova after the storm on Route 7. The moment it is released is hard to
time: hundreds of advances pass between your save and the release, and their number varies.

There's a better moment. If you **defeat** it, the game makes a **new one** each time you enter the Hall of Fame, and
only a few advances separate your save from that.

- **Defeat it, never catch it**, until it's shiny: a caught one never comes back, and one that's still roaming isn't
  replaced.
- The Hall of Fame saves your game. A miss means defeating it again and beating the League again.
- You see the result at once: the new one is registered in your **Pokédex**, shiny form included.

## 1. Release it and defeat it {#release}

1. After the 8th badge, talk to the woman in the gate to Route 10, go to Route 7 in the storm, and enter the old lady's
   house. The roamer appears when you come out.
2. Find it and defeat it. It flees on its turn, so be faster than it or use a priority move.

## 2. Pick a target {#target}

**Gen 5 → Static**, Searcher, with your profile:

- *Category* **Roamers**, and your *Pokemon*. *Shiny* Star/Square.
- *Initial IV Advances* and *Max IV Advances* 0, and **no IV filter**: the battles before the Hall of Fame move the IV
  RNG, so the IVs will be random. The nature is as shown.
- *Initial Advances* **20**, *Max Advances* 50, one day, keypresses 0 to 2.

Note the date, time, buttons and the **advance**.

## 3. The champion rematch {#champion}

1. Beat the Elite Four again. **Save just before Alder**, without walking far into his room. C-Gear off.
2. Hit your seed as in the [static guide](/pokeguideplus/bw/static/#attempt), and check it with about ten Chatot cries
   against the *Chatot* column. Wrong seed: reset.
3. Go on with Chatot until you've heard the pitch **7 advances before** your target (for target 40, the one on row 33).
   Alder's battle uses the next 6 (one per Pokémon he has), and the new roamer takes the one after.
4. Close the menu, talk to Alder and win. **Don't send Chatot out** in this battle.
5. After the Hall of Fame and the credits, open the Pokédex, then its forms. Shiny? [Go and catch it](#catch). Not shiny?
   Defeat it and try again.

## White: at the end of the story {#story}

The story's ending also plays the Hall of Fame event. If you're playing White and haven't beaten N yet, you can try it
there once, with the champion rematch as your second chance.

*This part was measured in the game's code and hasn't been done on a console yet. Black's ending hasn't been checked: in
Black, use the rematch.*

N's close-ups use one advance **each time he blinks**, so you count his blinks and choose when to go on.

1. Before N's Castle, release Thundurus and defeat it. Keep **one free party slot**, C-Gear off.
2. Save in N's hall. Search as [above](#target), with *Initial Advances* **40**.
3. Hit the seed, check it with Chatot, and stop **29 advances before** your target: 19 for the battles and scenes, and 10
   for blinks.
4. Catch Zekrom (it goes in your free slot) and beat N. No Chatot in any battle.
5. In N's close-up after the battle, **count his blinks**. Close its last text box just after a blink.
6. Beat Ghetsis. In the farewell close-up, keep counting from where you were. His last line waits as long as you like:
   press A right after the **10th blink** in all, within a second and a half.
7. After the credits, open the Pokédex: Thundurus's forms tell you.

He blinks about every three seconds. At a normal reading pace you'll have seen about six by the last line, so ten leaves
some room.

## 4. Catch it {#catch}

A shiny roamer stays shiny when it flees, and it's saved with your game: take your time. The Pokédex shows where it is.
Lead with a fast Pokémon, and throw the Master Ball first.

## Not shiny? {#problems}

- **Pokédex shows only the normal form:** you were on another advance. Did Chatot come out in the
  battle? Did you stop 7 before your target?
- **It wasn't replaced at all:** the first one was still roaming. Defeat it before going to the League.
- **The pitches never match:** the first one is still roaming, and it moves the RNG at boot; or it's another Timer0, see
  the [static guide](/pokeguideplus/bw/static/#troubleshooting).
