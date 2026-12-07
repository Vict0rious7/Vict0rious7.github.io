---
description: A static Pokémon in FireRed and LeafGreen with a chosen nature, five or six perfect IVs and Hidden Power, using every initial-seed option (held buttons included), with PokeFinderPlus and PokeTimerPlus.
status: method-proven
facts:
  You need: The [static guide](/pokeguideplus/frlg/static/) done once, a free party slot, Game Corner coins or the Celadon Eevee for practice, Rare Candies for low-level targets
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

The beginner guides look for any shiny with your settings. A competitive Pokémon (a nature, near-perfect IVs, a
Hidden Power type) is much rarer, so you need **every** way the game has of changing its initial seed: the sound and
button options, the title-screen button, and buttons held during the boot.

Whether such a target is also shiny depends on your TID and SID. With most IDs there is none: decide first whether you
want the shiny or the stats.

## 1. Find the targets {#search}

**Gen 3 → Static** with your profile.

1. **FRLG initial seed** box: *Game* and *Console*, and **Any** for *Sound*, *Button Mode*, *Seed Button* and *Extra
   Button*.
2. **Searcher**: *Method* Method 1, *Category* and *Pokemon*, *Nature*, *Hidden Power* type, and the IVs: 30–31 on
   the stats that matter (you can leave Attack or Special Attack open if it doesn't use them). Hidden Power Fire,
   Fighting, Psychic and Rock can't have a 31 Speed with every other stat perfect.
3. Shiny: leave it on Any unless you checked that your IDs allow one.
4. **Search.** Sorted by **Total Time**; compare a few targets (the ability column matters too). The *Settings*
   column says which options and buttons each one needs.

## 2. The extra buttons {#extra-buttons}

The *Settings* of your target may include an *Extra Button*: a button held while the game boots. Each changes the
seed table.

| Extra Button | What you do |
|---|---|
| None | Nothing until the title screen |
| Startup Select | Hold **Select** before switching on, through the whole intro, and keep it held during your title-screen press. Let go of everything at the file screen |
| Startup A | Hold **A** while switching on and through the intro; let go when the leaves (LeafGreen) or flames (FireRed) appear on the title screen. Then make your title-screen press |
| Blackout R / A / L / A+L | Switch on with nothing held. Press and hold the button(s) during the **black screen between the copyright text and the Game Freak logo**; let go when the leaves or flames appear. Then make your title-screen press |

Startup Select is the easiest. The blackout window is short but well within human timing after a few tries.

## 3. Practise on a quick gift {#practice}

Your target may take five minutes or more per attempt. Lock in the **seed** first on something quick and high-level:
the Celadon **Eevee** if you still have it, or a Game Corner prize (Dratini in LeafGreen, Scyther in FireRed).

1. Set the game's options to the target's *Settings*, save in front of the gift, switch off.
2. PokeTimerPlus: **FRLG Static**, *Seed time* from your target, *Target advance* **800** (enough to reach the
   prize).
3. Make attempts with the target's buttons. Look each one up in the Generator (right-click your target →
   **Calibrate in Generator**, *Category* and *Pokemon* the gift, advances 600 to 1000): the seed you hit tells you
   whether your held buttons worked.
4. Update only the seed part (leave the advance *Hit* empty) until you land within 16 to 33 ms of the target seed
   several times in a row.

No result at all: the held button or an option was wrong. Check them before changing the timer.

## 4. Attempts on the target {#attempt}

1. Save in front of your target, with the right options.
2. PokeTimerPlus: set *Target advance* to your target's, and the **advance calibration back to 0**. Keep the seed
   calibration from your practice.
3. Right-click your target → **Calibrate in Generator** (advances 1000 each side of the target).
4. Make the attempt with the same buttons, and the final press from the
   [reference](/pokeguideplus/frlg/reference/#final-press).

The first attempt measures the encounter's own delay, often far off (Lugia, Ho-Oh and Deoxys by hundreds of advances).
Update the advance from attempts that hit the target seed; then narrow the Generator's window to avoid false matches.

From here it's the [static guide](/pokeguideplus/frlg/static/#adjust): land within 16–50 ms and 1–3 advances, and only
adjust when you keep missing on the same side.
