"""
Breakout - A Retro Arcade Game
Built with Python and Tkinter (no external libraries!)

Controls:
- Arrow Left/Right or A/D to move the paddle
- Spacebar to launch the ball
- P to pause/unpause
- R to restart after game over
- ESC to quit
"""

import tkinter as tk
import random
import math


class BreakoutGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧱 BREAKOUT 🧱")
        self.root.configure(bg='#0a0a2e')
        
        # Game dimensions
        self.game_width = 800
        self.game_height = 600
        
        # Create main canvas with a border
        self.canvas = tk.Canvas(
            self.root, 
            width=self.game_width, 
            height=self.game_height,
            bg='#1a1a3e',
            highlightthickness=4,
            highlightbackground='#ff0066'
        )
        self.canvas.pack(padx=20, pady=20)
        
        # Game state
        self.running = False
        self.paused = False
        self.game_over = False
        self.ball_launched = False
        
        # Score and lives
        self.score = 0
        self.lives = 3
        self.level = 1
        
        # Colors for different brick rows (neon retro colors!)
        self.brick_colors = [
            '#ff0066',  # Pink/Red
            '#ff6600',  # Orange
            '#ffff00',  # Yellow
            '#33ff00',  # Green
            '#00ff99',  # Teal
            '#00ccff',  # Light Blue
            '#6600ff',  # Purple
        ]
        
        # Brick properties
        self.brick_rows = len(self.brick_colors)
        self.brick_cols = 12
        self.brick_width = 60
        self.brick_height = 25
        self.brick_padding = 4
        self.bricks = []
        
        # Paddle properties
        self.paddle_width = 120
        self.paddle_height = 15
        self.paddle_x = (self.game_width - self.paddle_width) // 2
        self.paddle_y = self.game_height - 40
        self.paddle_speed = 8
        
        # Ball properties
        self.ball_radius = 8
        self.ball_x = self.game_width / 2
        self.ball_y = self.paddle_y - self.ball_radius - 5
        self.base_speed = 6
        
        # Power-ups (appear randomly)
        self.powerups = []
        
        # Particle effects
        self.particles = []
        
        # Screen shake
        self.shake_duration = 0
        self.shake_magnitude = 0
        
        # Initialize game objects
        self.create_bricks()
        self.draw_paddle()
        self.draw_ball()
        self.draw_hud()
        
        # Bind keyboard events
        self.root.bind('<Key>', self.on_key_press)
        self.root.bind('<KeyRelease>', self.on_key_release)
        
        # Track key states
        self.keys_pressed = set()
        
        # Start the game loop
        self.game_loop()
        
        # Center window on screen
        self.center_window()
        
    def center_window(self):
        """Center the game window on the screen."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'+{x}+{y}')
        
    def create_bricks(self):
        """Create the brick layout."""
        # Clear existing bricks
        for brick in self.bricks:
            if 'id' in brick:
                self.canvas.delete(brick['id'])
        self.bricks = []
        
        # Calculate starting position to center bricks
        total_width = (self.brick_cols * (self.brick_width + self.brick_padding)) - self.brick_padding
        start_x = (self.game_width - total_width) // 2
        
        for row in range(self.brick_rows):
            for col in range(self.brick_cols):
                x = start_x + col * (self.brick_width + self.brick_padding)
                y = 60 + row * (self.brick_height + self.brick_padding)
                
                # Some bricks require multiple hits (based on level and position)
                if self.level > 1:
                    # Top rows are harder in higher levels
                    if row < self.level - 1 and random.random() < 0.3:
                        hits = 2
                    else:
                        hits = 1
                else:
                    hits = 1
                
                color = self.brick_colors[row]
                
                # Draw the brick with a slight gradient effect (using outline)
                brick_id = self.canvas.create_rectangle(
                    x, y, 
                    x + self.brick_width, y + self.brick_height,
                    fill=color,
                    outline='#ffffff',
                    width=1
                )
                
                # Add shine/gloss effect
                highlight_id = self.canvas.create_line(
                    x + 3, y + 4,
                    x + self.brick_width - 3, y + 6,
                    fill='white',
                    width=2
                )
                
                self.bricks.append({
                    'id': brick_id,
                    'highlight_id': highlight_id,
                    'x': x,
                    'y': y,
                    'width': self.brick_width,
                    'height': self.brick_height,
                    'color': color,
                    'hits': hits,
                    'max_hits': hits,
                    'active': True
                })
                
    def draw_paddle(self):
        """Draw or redraw the paddle."""
        # Delete old paddle if exists
        for item in self.canvas.find_withtag('paddle'):
            self.canvas.delete(item)
        
        # Create gradient effect with multiple rectangles
        colors = ['#0066ff', '#0088ff', '#33aaff']
        for i, color in enumerate(colors):
            offset_y = -i * 2
            self.canvas.create_rectangle(
                self.paddle_x, self.paddle_y + offset_y,
                self.paddle_x + self.paddle_width, self.paddle_y + self.paddle_height + offset_y,
                fill=color,
                outline='#66ccff',
                width=2,
                tags='paddle'
            )
        
        # Add glow effect (larger semi-transparent rectangle)
        self.canvas.create_rectangle(
            self.paddle_x - 3, self.paddle_y - 3,
            self.paddle_x + self.paddle_width + 3, self.paddle_y + self.paddle_height + 3,
            fill='',
            outline='#00ccff',
            width=1,
            tags='paddle'
        )
        
    def draw_ball(self):
        """Draw or redraw the ball."""
        for item in self.canvas.find_withtag('ball'):
            self.canvas.delete(item)
        
        # Ball glow
        self.canvas.create_oval(
            self.ball_x - self.ball_radius - 3,
            self.ball_y - self.ball_radius - 3,
            self.ball_x + self.ball_radius + 3,
            self.ball_y + self.ball_radius + 3,
            fill='',
            outline='#ffcc00',
            width=2,
            tags='ball'
        )
        
        # Main ball
        self.canvas.create_oval(
            self.ball_x - self.ball_radius,
            self.ball_y - self.ball_radius,
            self.ball_x + self.ball_radius,
            self.ball_y + self.ball_radius,
            fill='#ffffff',
            outline='#ffff00',
            width=1,
            tags='ball'
        )
        
    def draw_hud(self):
        """Draw the heads-up display."""
        # Clear old HUD
        for item in self.canvas.find_withtag('hud'):
            self.canvas.delete(item)
        
        # Background bar
        self.canvas.create_rectangle(
            0, 0, self.game_width, 50,
            fill='#0a0a2e',
            outline='#333366',
            width=2,
            tags='hud'
        )
        
        # Score
        score_font = ('Courier', 18, 'bold')
        self.canvas.create_text(
            100, 25,
            text=f'SCORE: {self.score}',
            fill='#ffff00',
            font=score_font,
            tags='hud'
        )
        
        # Lives (display as small balls)
        for i in range(self.lives):
            self.canvas.create_oval(
                350 + i * 25, 15,
                368 + i * 25, 35,
                fill='#ff3366',
                outline='#ffffff',
                width=1,
                tags='hud'
            )
        
        # Level
        self.canvas.create_text(
            700, 25,
            text=f'LEVEL {self.level}',
            fill='#00ff99',
            font=('Courier', 18, 'bold'),
            tags='hud'
        )
        
    def on_key_press(self, event):
        """Handle key press events."""
        self.keys_pressed.add(event.keysym)
        
        if event.keysym == 'space':
            if not self.ball_launched and not self.game_over:
                self.launch_ball()
                
        elif event.keysym in ('p', 'P'):
            if not self.game_over:
                self.paused = not self.paused
                if self.paused:
                    self.draw_pause_screen()
                else:
                    for item in self.canvas.find_withtag('pause'):
                        self.canvas.delete(item)
                        
        elif event.keysym in ('r', 'R'):
            if self.game_over:
                self.restart_game()
                
        elif event.keysym == 'Escape':
            self.root.quit()
            
    def on_key_release(self, event):
        """Handle key release events."""
        self.keys_pressed.discard(event.keysym)
        
    def launch_ball(self):
        """Launch the ball from the paddle."""
        self.ball_launched = True
        # Randomize initial direction slightly
        angle = random.uniform(-0.5, 0.5)
        speed = self.base_speed + (self.level - 1) * 0.5
        
        self.ball_dx = math.sin(angle) * speed
        self.ball_dy = -abs(math.cos(angle) * speed)
        
    def move_paddle(self):
        """Move the paddle based on key input."""
        if 'Left' in self.keys_pressed or 'a' in self.keys_pressed or 'A' in self.keys_pressed:
            self.paddle_x -= self.paddle_speed
        
        if 'Right' in self.keys_pressed or 'd' in self.keys_pressed or 'D' in self.keys_pressed:
            self.paddle_x += self.paddle_speed
        
        # Keep paddle within bounds
        self.paddle_x = max(0, min(self.game_width - self.paddle_width, self.paddle_x))
        
    def move_ball(self):
        """Move the ball and handle collisions."""
        if not self.ball_launched:
            # Ball follows the paddle before launch
            self.ball_x = self.paddle_x + self.paddle_width / 2
            return
            
        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy
        
        # Wall collisions (left and right)
        if self.ball_x - self.ball_radius <= 0 or self.ball_x + self.ball_radius >= self.game_width:
            self.ball_dx = -self.ball_dx
            self.create_bounce_effect(self.ball_x, self.ball_y)
            
        # Top wall collision
        if self.ball_y - self.ball_radius <= 50:  # Account for HUD
            self.ball_dy = abs(self.ball_dy)
            self.create_bounce_effect(self.ball_x, self.ball_y)
        
        # Bottom of screen (lose a life)
        elif self.ball_y + self.ball_radius >= self.game_height:
            self.lose_life()
            
    def check_paddle_collision(self):
        """Check if ball collides with paddle."""
        if not self.ball_launched:
            return
            
        # Simple AABB collision detection
        if (self.ball_x + self.ball_radius > self.paddle_x and 
            self.ball_x - self.ball_radius < self.paddle_x + self.paddle_width and
            self.ball_y + self.ball_radius > self.paddle_y and
            self.ball_y + self.ball_radius < self.paddle_y + self.paddle_height):
            
            # Calculate hit position (0 = left, 1 = right)
            hit_pos = (self.ball_x - self.paddle_x) / self.paddle_width
            
            # Angle based on where ball hits paddle (-60 to +60 degrees)
            angle = (hit_pos - 0.5) * math.pi * 0.67
            
            speed = math.sqrt(self.ball_dx**2 + self.ball_dy**2)
            
            # Ensure upward direction
            if self.ball_dy > 0:
                self.ball_dx = math.sin(angle) * speed
                self.ball_dy = -abs(math.cos(angle) * speed)
            else:
                self.ball_dx = math.sin(angle) * speed
            
            # Add some randomness for fun
            self.ball_dx += random.uniform(-0.5, 0.5)
            
            self.create_bounce_effect(self.ball_x, self.paddle_y)
            self.shake_screen(3, 5)
            
    def check_brick_collisions(self):
        """Check if ball collides with any bricks."""
        for brick in self.bricks:
            if not brick['active']:
                continue
                
            # Check collision
            if (self.ball_x + self.ball_radius > brick['x'] and 
                self.ball_x - self.ball_radius < brick['x'] + brick['width'] and
                self.ball_y + self.ball_radius > brick['y'] and
                self.ball_y - self.ball_radius < brick['y'] + brick['height']):
                
                # Determine collision side for proper bounce
                overlap_left = (self.ball_x + self.ball_radius) - brick['x']
                overlap_right = (brick['x'] + brick['width']) - (self.ball_x - self.ball_radius)
                overlap_top = (self.ball_y + self.ball_radius) - brick['y']
                overlap_bottom = (brick['y'] + brick['height']) - (self.ball_y - self.ball_radius)
                
                min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)
                
                if min_overlap == overlap_left or min_overlap == overlap_right:
                    self.ball_dx = -self.ball_dx
                else:
                    self.ball_dy = -self.ball_dy
                
                # Damage brick
                brick['hits'] -= 1
                self.create_brick_hit_effect(brick)
                
                if brick['hits'] <= 0:
                    # Destroy brick
                    brick['active'] = False
                    self.canvas.delete(brick['id'])
                    self.canvas.delete(brick['highlight_id'])
                    
                    # Score based on row (higher rows = more points)
                    row_score = int((self.brick_rows - (brick['y'] - 60) // 
                                   (self.brick_height + self.brick_padding))) * 10
                    self.score += row_score
                    
                    # Chance to spawn power-up
                    if random.random() < 0.1:  # 10% chance
                        self.spawn_powerup(brick['x'] + brick['width']/2, 
                                         brick['y'] + brick['height']/2)
                    
                    self.shake_screen(5, 8)
                else:
                    # Brick still active but damaged - change color
                    alpha = brick['hits'] / brick['max_hits']
                    new_color = f'#{int(255*alpha):02x}{int(153*alpha):02x}ff'
                    self.canvas.itemconfig(brick['id'], fill=new_color)
                
                # Update HUD and break (only one brick per frame)
                self.draw_hud()
                return
                
    def lose_life(self):
        """Handle losing a life."""
        self.lives -= 1
        self.shake_screen(10, 20)
        
        if self.lives <= 0:
            # Game over
            self.game_over = True
            self.draw_game_over_screen()
        else:
            # Reset ball position
            self.ball_launched = False
            self.ball_x = self.paddle_x + self.paddle_width / 2
            self.ball_y = self.paddle_y - self.ball_radius - 5
            
    def check_level_complete(self):
        """Check if all bricks are destroyed."""
        active_bricks = sum(1 for brick in self.bricks if brick['active'])
        
        if active_bricks == 0:
            # Level complete!
            self.level += 1
            self.create_level_transition()
            
    def create_brick_hit_effect(self, brick):
        """Create visual effect when a brick is hit."""
        center_x = brick['x'] + brick['width'] / 2
        center_y = brick['y'] + brick['height'] / 2
        
        # Add particles
        for _ in range(8):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 5)
            self.particles.append({
                'x': center_x,
                'y': center_y,
                'dx': math.cos(angle) * speed,
                'dy': math.sin(angle) * speed,
                'life': 30,
                'max_life': 30,
                'color': brick['color'],
                'size': random.randint(2, 5)
            })
            
    def create_bounce_effect(self, x, y):
        """Create visual effect when ball bounces."""
        for _ in range(4):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(1, 3)
            self.particles.append({
                'x': x,
                'y': y,
                'dx': math.cos(angle) * speed,
                'dy': math.sin(angle) * speed,
                'life': 20,
                'max_life': 20,
                'color': '#ffffff',
                'size': random.randint(1, 3)
            })
            
    def spawn_powerup(self, x, y):
        """Spawn a power-up at the given position."""
        types = ['wide_paddle', 'slow_ball']
        type_name = random.choice(types)
        
        colors = {
            'wide_paddle': '#00ff00',
            'slow_ball': '#ffff00'
        }
        
        symbols = {
            'wide_paddle': '«»',
            'slow_ball': '⏱'
        }
        
        powerup_id = self.canvas.create_text(
            x, y,
            text=symbols[type_name],
            fill=colors[type_name],
            font=('Arial', 12, 'bold'),
            tags='powerup'
        )
        
        self.powerups.append({
            'id': powerup_id,
            'x': x,
            'y': y,
            'type': type_name,
            'active': True
        })
        
    def check_powerup_collisions(self):
        """Check if paddle catches any power-ups."""
        for powerup in self.powerups:
            if not powerup['active']:
                continue
                
            # Check collision with paddle
            if (powerup['x'] > self.paddle_x and 
                powerup['x'] < self.paddle_x + self.paddle_width and
                powerup['y'] > self.paddle_y - 10):
                
                # Apply power-up effect
                self.apply_powerup(powerup['type'])
                
                # Remove power-up
                self.canvas.delete(powerup['id'])
                powerup['active'] = False
                
    def apply_powerup(self, type_name):
        """Apply a power-up effect."""
        if type_name == 'wide_paddle':
            self.paddle_width = min(200, self.paddle_width + 40)
            self.draw_paddle()
            
        elif type_name == 'slow_ball':
            # Slow down the ball temporarily
            speed_mult = 0.7
            if hasattr(self, 'ball_dx'):
                self.ball_dx *= speed_mult
                self.ball_dy *= speed_mult
            
    def update_powerups(self):
        """Update power-up positions."""
        for powerup in self.powerups:
            if powerup['active']:
                powerup['y'] += 2
                
                # Update position on canvas
                self.canvas.move(powerup['id'], 0, 2)
                
                # Remove if off screen
                if powerup['y'] > self.game_height:
                    self.canvas.delete(powerup['id'])
                    powerup['active'] = False
                    
    def update_particles(self):
        """Update particle effects."""
        for i in range(len(self.particles) - 1, -1, -1):
            p = self.particles[i]
            
            # Remove old particles
            if 'id' not in p:
                p['id'] = self.canvas.create_oval(
                    p['x'] - p['size'], p['y'] - p['size'],
                    p['x'] + p['size'], p['y'] + p['size'],
                    fill=p['color'],
                    outline='',
                    tags='particle'
                )
            
            # Move particle
            self.canvas.move(p['id'], p['dx'], p['dy'])
            p['x'] += p['dx']
            p['y'] += p['dy']
            
            # Reduce life
            p['life'] -= 1
            
            if p['life'] <= 0:
                self.canvas.delete(p['id'])
                self.particles.pop(i)
                
    def shake_screen(self, magnitude, duration):
        """Start screen shake effect."""
        self.shake_magnitude = magnitude
        self.shake_duration = duration
        
    def apply_shake(self):
        """Apply screen shake if active."""
        if self.shake_duration > 0:
            dx = random.randint(-self.shake_magnitude, self.shake_magnitude)
            dy = random.randint(-self.shake_magnitude, self.shake_magnitude)
            
            # Move canvas slightly (this is a visual trick)
            self.canvas.config(highlightbackground='#ff0066')
            self.shake_duration -= 1
            
    def draw_pause_screen(self):
        """Draw the pause screen overlay."""
        for item in self.canvas.find_withtag('pause'):
            self.canvas.delete(item)
        
        # Semi-transparent background
        self.canvas.create_rectangle(
            0, 50, self.game_width, self.game_height - 50,
            fill='#000000',
            stipple='gray50',
            tags='pause'
        )
        
        # PAUSED text with glow
        font = ('Courier', 64, 'bold')
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 - 30,
            text="PAUSED",
            fill='#ffff00',
            font=font,
            tags='pause'
        )
        
        # Instructions
        instructions = "Press P to resume"
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 + 40,
            text=instructions,
            fill='#ffffff',
            font=('Courier', 16),
            tags='pause'
        )
        
    def draw_game_over_screen(self):
        """Draw the game over screen."""
        # Dark overlay
        self.canvas.create_rectangle(
            0, 50, self.game_width, self.game_height - 50,
            fill='#000000',
            stipple='gray75',
            tags='gameover'
        )
        
        # GAME OVER text with retro styling
        font = ('Courier', 48, 'bold')
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 - 60,
            text="GAME OVER",
            fill='#ff0066',
            font=font,
            tags='gameover'
        )
        
        # Score display
        score_font = ('Courier', 24)
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 - 10,
            text=f"Final Score: {self.score}",
            fill='#ffff00',
            font=score_font,
            tags='gameover'
        )
        
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 + 30,
            text=f"Level Reached: {self.level}",
            fill='#00ff99',
            font=score_font,
            tags='gameover'
        )
        
        # Restart instruction
        restart_text = "Press R to Play Again"
        self.canvas.create_text(
            self.game_width // 2, self.game_height // 2 + 80,
            text=restart_text,
            fill='#ffffff',
            font=('Courier', 16),
            tags='gameover'
        )
        
    def create_level_transition(self):
        """Create visual effect for level transition."""
        # Flash the screen white briefly (using particles)
        for _ in range(50):
            x = random.uniform(0, self.game_width)
            y = random.uniform(50, self.game_height)
            speed = random.uniform(0.5, 2)
            
            self.particles.append({
                'x': x,
                'y': y,
                'dx': random.uniform(-1, 1),
                'dy': random.uniform(-1, 1),
                'life': 60,
                'max_life': 60,
                'color': '#ffffff',
                'size': random.randint(3, 8)
            })
        
        # Reset for next level
        self.bricks = []
        self.create_bricks()
        self.ball_launched = False
        
        # Increase difficulty slightly
        self.paddle_width = max(60, 120 - (self.level * 5))
        self.draw_paddle()
        
    def restart_game(self):
        """Restart the game."""
        # Clear all visual effects
        for tag in ['gameover', 'pause']:
            for item in self.canvas.find_withtag(tag):
                self.canvas.delete(item)
                
        # Reset game state
        self.score = 0
        self.lives = 3
        self.level = 1
        self.game_over = False
        self.paused = False
        
        # Reset paddle and ball
        self.paddle_width = 120
        self.paddle_x = (self.game_width - self.paddle_width) // 2
        self.ball_launched = False
        
        # Clear power-ups and particles
        for p in self.powerups:
            if 'id' in p:
                self.canvas.delete(p['id'])
        self.powerups = []
        
        for p in self.particles:
            if 'id' in p:
                self.canvas.delete(p['id'])
        self.particles = []
        
        # Recreate bricks and redraw everything
        self.bricks = []
        self.create_bricks()
        self.draw_paddle()
        self.draw_ball()
        self.draw_hud()
        
    def game_loop(self):
        """Main game loop."""
        if not self.paused and not self.game_over:
            # Update game logic
            self.move_paddle()
            self.move_ball()
            self.check_paddle_collision()
            self.check_brick_collisions()
            self.update_powerups()
            self.check_powerup_collisions()
            
            # Check level completion
            if not self.game_over:
                self.check_level_complete()
        
        # Update visual effects (always run these)
        self.update_particles()
        self.apply_shake()
        
        # Redraw dynamic elements
        if not self.paused:
            self.draw_paddle()
            self.draw_ball()
            
        # Schedule next frame (60 FPS target)
        self.root.after(16, self.game_loop)
        
    def run(self):
        """Start the game."""
        self.running = True
        self.root.mainloop()


if __name__ == "__main__":
    print("🧱 BREAKOUT 🧱")
    print("=" * 40)
    print("\nControls:")
    print("  ← → or A/D : Move paddle")
    print("  SPACE       : Launch ball")
    print("  P           : Pause/Resume")
    print("  R           : Restart (after game over)")
    print("  ESC         : Quit")
    print("\nDestroy all bricks to advance!")
    print("=" * 40)
    
    game = BreakoutGame()
    game.run()
