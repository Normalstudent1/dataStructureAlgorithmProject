# Terminal Catacomb Crawler

A classic roguelike catacomb/dungeons crawler game built for the terminal using Python and the `blessed` library.

## Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [How to Play](#how-to-play)
- [Project Structure](#project-structure)
- [Technical Details](#technical-details)

## Features

- **Classic ASCII Graphics**: Retro-style dungeon visualization with colored tiles
- **Smooth Movement**: Navigate with WASD keys or arrow keys
- **Real-time Rendering**: Efficient viewport-based rendering system
- **Player Stats**: Health, experience, level, and combat stats tracking
- **Inventory System**: Basic inventory management (expandable)
- **Cross-platform**: Works on Windows, macOS, and Linux terminals

## Screenshots

```
###############################
###############.......#########
#######......##@......#.......#
###...................#.......#
#.............#.......#.......#
#..>...####.....#######.......#
#......####................####
...........................####

==================================================
Health: ████████████████████ (100/100)
EXP:    ░░░░░░░░░░░░░░░░░░░░ (0/100)
Level: 1 | Attack: 10 | Defense: 5 | Position: (24, 4)

--------------------------------------------------
Controls: WASD/Arrows=Move | Q=Quit | I=Inventory
```

## How to Play

1. Start the game:
   ```bash
   python main.py
   ```

2. **Controls**:
   - `W/A/S/D` or `Arrow Keys` - Move your character (@)
   - `I` - Open inventory
   - `Q` - Quit game
   - `Z` - Undo move

3. **Game Elements**:
   - `@` - Your character (player)
   - `#` - Walls (impassable)
   - `.` - Floor (walkable)
   - `+` - Doors
   - `>` - Stairs going down
   - `<` - Stairs going up

## Project Structure

```
terminal-dungeon-crawler/
├── main.py              # Game entry point
├── requirements.txt     # Python dependencies
├── game/
│   ├── __init__.py
│   ├── engine.py        # Main game loop and engine
│   ├── player.py        # Player character logic
│   ├── level.py         # Level generation and management
│   └── ui.py           # User interface and rendering
└── README.md
```

## Technical Details

- **Game Engine**: Custom event-driven game loop with input handling
- **Terminal Library**: `blessed` for cross-platform terminal control
- **Rendering**: Viewport-based rendering with configurable view radius
- **Architecture**: Modular design with separated concerns (engine, UI, player, level)
