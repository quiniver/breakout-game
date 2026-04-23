# 🧱 BREAKOUT - Retro Arcade Game

A classic Breakout arcade game built entirely with Python and Tkinter. No external libraries needed!

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/Tkinter-Built--in-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎮 Preview

A retro-styled Breakout game with neon visuals, particle effects, and smooth gameplay. Destroy colorful bricks, collect power-ups, and advance through increasingly challenging levels!

### Screenshots

**Main Gameplay:**
- Neon-colored brick rows (7 colors across 12 columns)
- Glowing paddle with gradient effect
- Particle explosions on brick destruction
- Screen shake on impacts

![Breakout Game](https://raw.githubusercontent.com/quiniver/breakout-game/main/screenshot.png)

## ✨ Features

### Visual Effects
- 🌈 **Neon Color Scheme**: Pink, orange, yellow, green, teal, blue, and purple bricks
- ✨ **Glowing Elements**: Paddle and ball have neon glow effects
- 💥 **Particle System**: Explosions when bricks break, sparkles on bounce
- 📳 **Screen Shake**: Impact feedback on brick destruction and wall bounces
- 🎆 **Level Transitions**: Fireworks celebration when clearing all bricks

### Gameplay Mechanics
- 🏓 **Smart Paddle Physics**: Ball angle changes based on where it hits the paddle
- 💪 **Multi-Hit Bricks**: Some bricks require multiple hits (in higher levels)
- ⚡ **Power-Ups**: Random drops that give you advantages
  - `«»` Wide Paddle: Increases paddle width
  - `⏱` Slow Ball: Reduces ball speed temporarily
- 📈 **Progressive Difficulty**: Each level increases ball speed and shrinks paddle

### Scoring System
| Brick Row | Points |
|-----------|--------|
| Top Row   | 70 pts |
| 2nd Row   | 60 pts |
| 3rd Row   | 50 pts |
| 4th Row   | 40 pts |
| 5th Row   | 30 pts |
| 6th Row   | 20 pts |
| Bottom Row| 10 pts |

## 🚀 Installation & Setup

### Requirements
- **Python 3.x** (comes with tkinter pre-installed on most systems)

That's it! No additional libraries needed.

### Quick Start

```bash
# Clone the repository
git clone https://github.com/quiniver/breakout-game.git

# Navigate to the game directory
cd breakout-game

# Run the game
python breakout.py
```

Or simply download `breakout.py` and run it directly:

```bash
python breakout.py
```

## 🎮 Controls

| Key | Action |
|-----|--------|
| **← →** or **A/D** | Move paddle left/right |
| **SPACE** | Launch ball / Start game |
| **P** | Pause/Resume game |
| **R** | Restart (after game over) |
| **ESC** | Quit game |

## 📊 Game Rules

1. **Objective**: Destroy all bricks to advance to the next level
2. **Lives**: You start with 3 lives (displayed as red balls in HUD)
3. **Ball Launch**: Press SPACE to launch the ball from the paddle
4. **Bouncing**: 
   - Ball bounces off walls and paddle
   - Ball angle depends on where it hits the paddle
5. **Losing a Life**: Ball falls below the paddle
6. **Game Over**: All lives lost
7. **Level Complete**: All bricks destroyed

## 🎨 Customization

Want to modify the game? Here are key areas in `breakout.py`:

### Game Settings (in `__init__`)
```python
self.game_width = 800      # Window width
self.game_height = 600     # Window height
self.paddle_speed = 8      # Paddle movement speed
self.base_speed = 6        # Initial ball speed
```

### Brick Configuration
```python
self.brick_rows = 7        # Number of rows
self.brick_cols = 12       # Columns per row
self.brick_width = 60      # Individual brick width
self.brick_height = 25     # Individual brick height
self.brick_padding = 4     # Space between bricks
```

### Colors (Neon Palette)
```python
self.brick_colors = [
    '#ff0066',  # Pink/Red
    '#ff6600',  # Orange  
    '#ffff00',  # Yellow
    '#33ff00',  # Green
    '#00ff99',  # Teal
    '#00ccff',  # Light Blue
    '#6600ff',  # Purple
]
```

### Power-Up Drop Rate
```python
if random.random() < 0.1:  # Currently 10% chance per brick destroyed
    self.spawn_powerup(...)
```

## 🏗️ Architecture

The game is built with a clean object-oriented structure:

- **BreakoutGame**: Main class handling all game logic
- **Canvas-based Rendering**: All graphics drawn on tkinter Canvas
- **Particle System**: Custom particle effects for visual feedback
- **State Management**: Handles running, paused, and game over states
- **Event Loop**: 60 FPS target using `root.after()`

### Key Methods:
```python
create_bricks()          # Generate brick layout
move_ball()              # Ball physics & movement
check_paddle_collision() # Paddle bounce logic  
check_brick_collisions() # Brick hit detection
update_particles()       # Particle effect system
game_loop()              # Main game loop (60 FPS)
```

## 🐛 Troubleshooting

**Game won't start?**
- Ensure Python 3.x is installed: `python --version`
- Check tkinter is available: `python -c "import tkinter; print('OK')"`

**Display issues?**
- Resize window if needed (game centers automatically)
- Try running in fullscreen mode by modifying game dimensions

**Performance problems?**
- Game targets 60 FPS but will run smoothly on most systems
- Reduce particle effects by lowering counts in `create_brick_hit_effect()`

## 📝 License

MIT License - Feel free to use, modify, and distribute!

## 🙏 Credits

Built with ❤️ using Python's built-in tkinter library. Inspired by the classic 1976 Breakout arcade game by Atari.

---

**Enjoy the retro gaming experience!** 🕹️✨

> *"Break out!"* - Every gamer since 1976
