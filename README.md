# The Farmer Was Replaced — Complete Beginner Course

A free, beginner-friendly, 23-lesson course for **The Farmer Was Replaced**, the Steam programming game where a drone replaces the farmer and you automate the farm with a Python-like language.

**Live course:** https://mightyman007.github.io/the-farmer-was-replaced-course/

## What this is

A guided path from your very first `harvest()` to a multi-drone, self-buying farm. Every lesson teaches one programming idea, connects it to something the drone can do, and gives you a small challenge. The course follows the game's real unlock costs, so you always have the tools a lesson requires.

- 23 lessons across eight parts
- Complete beginner pacing — no prior coding experience assumed
- Curated YouTube videos where a good one exists, plus record-it-yourself scripts for the gaps
- Exercises with hints and full answers
- 27 complete solution programs, copyable and downloadable as `.py`
- Hard-challenge solutions for cactus sorting, maze DFS, the dinosaur minigame, multi-drone fleets, polyculture, auto-unlock, and a full automation script
- Progress tracking saved in your browser
- One self-contained `index.html` — no build step, no dependencies

## How to use it

### Online

Open the GitHub Pages link above.

### Locally

```bash
git clone https://github.com/mightyman007/the-farmer-was-replaced-course.git
cd the-farmer-was-replaced-course
# Open index.html in your browser
```

The page works offline except for the embedded YouTube videos. Progress is stored in your browser's `localStorage`.

### In the game

The game's language is Python-like, not full Python. Code is written in the in-game editor; the course uses the built-in editor and does not require an external one.

## Course map

| Part | Lessons | Focus |
|---|---|---|
| Part 0 · Start here | 1 | Setup and how to learn |
| Part 1 · First automation | 2–7 | Commands, loops, movement, planting, senses, carrots |
| Part 2 · Programming foundations | 8–9 | Variables, functions |
| Part 3 · The working farm | 10–11 | Trees, lists, full-field sweeps |
| Part 4 · Advanced crops | 12–15 | Pumpkins, sunflowers, cactus sorting, polyculture |
| Part 5 · Special economies | 16–17 | Mazes, dinosaurs |
| Part 6 · Scale & automation | 18–21 | Drone fleets, modules, auto-unlock, timing |
| Part 7 · Endgame | 22–23 | Leaderboard strategy, graduation project |

## Repository structure

```
.
├── index.html          # the entire course, self-contained
├── solutions/          # 27 standalone .py programs from the lessons
├── README.md
└── .nojekyll           # tells GitHub Pages to serve files as-is
```

The solution files are generated from the same code blocks shown in the lessons, so they stay in sync.

## Sources and accuracy

The course was written against the base game's 1.0 release and cross-checked with:

- [The Farmer Was Replaced Wiki](https://thefarmerwasreplaced.wiki.gg/) — unlock descriptions, costs, and mechanics
- [The Farmer Was Replaced — Lab](https://lucascerattors.github.io/the-farmer-was-replaced-lab/) — API reference, mechanics deep dives, and reference scripts
- The game's shipped API / `builtins.py`

The game is created by **Timon Herzog** and published by **Metaroot / Timon Herzog**. Video links point to their original creators on YouTube:

- Lone Debater7 (LD7) — programming guide series
- BitSculpt — full automation and maze DFS tutorials
- Dr. Incompetent — first-time let's play
- Flowengineer — full 1.0 playthrough
- Many A True Nerd — entertainment/overview

## Disclaimer

This is unofficial, fan-made educational material. It is not affiliated with or endorsed by Timon Herzog or Metaroot. All game names, mechanics, and assets belong to their respective owners.

Patches can change costs, unlock names, and mechanics. The course includes a version note and a reference section; if something differs in your save, trust the in-game docs and the API reference.

## License

Original course text and code examples are shared for personal learning. Game content remains the property of its owners. If you reuse the course material, a link back is appreciated.
