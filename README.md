# Astro Shooter

A small space shooter written in Python with a graphical window made using the built-in **tkinter** library. You fly a ship, shoot falling saucers, use shields, and survive as the levels get faster.

Made for the *Application of Information, Communication and Technology* course (ICT lab project, Fall 2026).

## Features

- Graphical window with a score, level, best score, lives and shield counter
- Move with the **mouse or the arrow keys**, shoot with a **click or Space**
- Move and shoot **at the same time**
- 3 lives and 2 shields per game
- A new level every 100 points, and enemies get faster with each level (up to a limit)
- START / RESTART button that works at any time, even in the middle of a game
- All graphics are shapes drawn in code, so there are no image files to install

## Requirements

- Python 3 with **tkinter**
- No other packages

tkinter comes with the standard Python installers for Windows and macOS. On some Linux systems you may need to install it first:

```bash
sudo apt install python3-tk
```

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python astro_shooter.py
```

On some systems the command is `python3 astro_shooter.py`.

4. Click **START / RESTART** to begin.

## Controls

| Action | Mouse | Keyboard |
|---|---|---|
| Move the ship | Move the mouse over the black screen | Left / Right arrow keys |
| Shoot | Left click | Hold Space (about 5 shots per second) |
| Shield | not available | S (2 per game, about 4.5 seconds each) |
| Start or restart | START / RESTART button | not available |

## Game rules

| Rule | Value |
|---|---|
| Lives | 3. You lose one when an enemy touches your ship |
| Shields | 2. While a shield is active, enemies are destroyed on contact without costing a life |
| Score | +10 points for every enemy you shoot |
| Levels | A new level every 100 points |
| Enemy speed | 3 + level pixels per update, with a limit of 10 (reached at level 7) |
| Missed enemies | They leave the screen without any penalty |
| Best score | Kept until the window is closed |

## How it works

The game is one file with about 237 lines and 15 functions. The main idea is the **game loop**: `game_loop()` runs every 30 milliseconds (about 33 times a second). On each run it:

1. counts down the shield timer,
2. sometimes creates a new enemy,
3. reads the keys that are held down (`handle_keys()`),
4. moves the bullets and the enemies (`move_bullets()`, `move_enemies()`),
5. checks collisions, and
6. schedules itself again with `window.after(30, game_loop)`.

Collisions use the rectangle around each shape (`canvas.bbox`). Held keys are stored in a set, which is why the ship can move and shoot together.

### Code map

| Lines | What is there |
|---|---|
| 1-38 | Imports, variables and `start_game` |
| 41-113 | Ship, shield, label, movement, keyboard handling, shooting, mouse |
| 116-128 | `create_enemy` (the saucer shapes) |
| 131-204 | `touching`, `move_bullets`, `move_enemies`, `game_loop` |
| 207-237 | Window, canvas, stars, button and key bindings |

## Project files

```
astro_shooter.py           the whole game
screenshot.png            gameplay picture used in this README
README.md                 this file
```

## Testing

We checked these cases by playing and with simulated test games:

| Test | Result |
|---|---|
| Move and shoot at the same time | Pass |
| Ship at the screen edge stays inside the window | Pass |
| Restart in the middle of a game (only one loop runs) | Pass |
| Two enemies hit the ship at once (lives never go below 0) | Pass |
| Early version ended in seconds because missed enemies cost a life | Fixed |

## Known limitations

- Collisions use rectangles, so an enemy touching the empty corner next to the ship can still count as a hit.
- Plain shapes only, no sound.
- The best score is not saved to a file.

## Ideas for the future

- A boss enemy
- Power-ups
- A pause key
- Sound effects and a saved high score

## Team

- **Tahreem Deedar**: collisions, movement of bullets and enemies, scoring, game loop, window and key bindings
- **Alina Furrukh**: setup and restart code, ship, shield, controls and enemy shapes

Instructor: Muhammad Ayan Baig

## Credits and AI use

The game idea and first version are ours. An AI assistant helped us simplify. We acknowledge this openly.
