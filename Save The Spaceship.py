import pygame
import random
import math
import sys


# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Falling Stars! Or Else...")

# Colors
BACKGROUND = (10, 5, 30)
SPACESHIP_COLOR = (0, 200, 255)
STAR_COLOR = (255, 255, 200)
ASTEROID_COLOR = (150, 100, 50)
TEXT_COLOR = (255, 220, 100)
UI_BG = (20, 15, 50, 180)

# Game variables
score = 0
lives = 3
level = 1
game_over = False
stars_collected = 0
stars_to_next_level = 5
title_screen = True  # Start on title screen

# Spaceship
spaceship_width = 60
spaceship_height = 40
spaceship_x = WIDTH // 2 - spaceship_width // 2
spaceship_y = HEIGHT - spaceship_height - 20
spaceship_speed = 8

# Falling objects
stars = []
asteroids = []
star_speed = 4
asteroid_speed = 5
star_spawn_timer = 0
asteroid_spawn_timer = 0

# Font
font = pygame.font.SysFont("Arial", 24)
title_font = pygame.font.SysFont("Arial", 36, bold=True)


# Clock
clock = pygame.time.Clock()

# Draw spaceship
def draw_spaceship(x,y):
    # Spaceship body
    pygame.draw.rect(screen, SPACESHIP_COLOR, (x, y, spaceship_width, spaceship_height),0, 10)
    pygame.draw.rect(screen, (0, 150, 200), (x, y, spaceship_width, spaceship_height),3, 10)

    # Spaceship cockpit
    pygame.draw.ellipse(screen, (200, 240, 255), (x + 15, y - 10, 30, 20))
    pygame.draw.ellipse(screen, (100, 220, 255), (x + 15, y - 10, 30, 20), 2)

    # Spaceship wings
    pygame.draw.polygon(screen, SPACESHIP_COLOR, [
    (x, y + spaceship_height - 10),
    (x - 20, y + spaceship_height + 20),
    (x + 10, y + spaceship_height - 10)
    ])
    pygame.draw.polygon(screen, SPACESHIP_COLOR, [
    (x + spaceship_width, y + spaceship_height - 10),
    (x + spaceship_width + 20, y + spaceship_height + 20),
    (x + spaceship_width - 10, y + spaceship_height - 10)
    ])
    # Spaceship engine glow
    for i in range(5):
        glow_size = random.randint(3, 8)
        pygame.draw.circle(screen, (0, 150, 255), (x + spaceship_width//2, y + spaceship_height + 15), glow_size)

# Draw star
def draw_star(x, y, size):
    pygame.draw.circle(screen, STAR_COLOR, (x, y), size)

    # Add sparkle effect
    for _ in range(4):
        angle = random.uniform(0, 2 * math.pi)
        length = random.randint(5, 10)
        sparkle_x = x + length * math.cos(angle)
        sparkle_y = y + length * math.sin(angle)
        pygame.draw.line(screen, (255, 255, 200), (x, y), (sparkle_x, sparkle_y), 2)

# Draw asteroid
def draw_asteroid(x, y, size):
    pygame.draw.circle(screen, ASTEROID_COLOR, (x, y), size)

    # Add asteroid details (changed from line to circle for correctness)
    for _ in range(4):
        angle = random.uniform(0, 2 * math.pi)
        offset = random.randint(3, 8)
        detail_x = x + offset * math.cos(angle)
        detail_y = y + offset * math.sin(angle)
        detail_size = random.randint(1, 3)
        # Changed from draw.line to draw.circle for asteroid details
        pygame.draw.circle(screen, (100, 70, 30), (int(detail_x), int(detail_y)), detail_size)

# Draw background stars
def draw_background():
    # Draw stars in the background
    for _ in range(100):
        x = random.randint(0, WIDTH)
        y = random.randint(0,HEIGHT)
        size = random.randint(1, 2)
        brightness = random.randint(150, 255)
        pygame.draw.circle(screen, (brightness, brightness, brightness), (x, y), size)

# Draw UI panel
def draw_ui():
    # Semi transparent UI panel
    ui_surface = pygame.Surface((WIDTH, 80), pygame.SRCALPHA)
    ui_surface.fill(UI_BG)
    screen.blit(ui_surface, (0, 0))

    # Draw game information
    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    lives_text = font.render(f"Lives: {lives}", True, TEXT_COLOR)
    level_text = font.render(f"Level: {level}", True, TEXT_COLOR)
    stars_text = font.render(f"Stars: {stars_collected}/{stars_to_next_level}", True, TEXT_COLOR)

    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 50))
    screen.blit(level_text, (WIDTH - 150, 20))
    screen.blit(stars_text, (WIDTH - 150, 50))

# Draw game over screen
def draw_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    game_over_text = title_font.render("Better luck next time!<3", True, (255, 100, 100))
    score_text = title_font.render(f"Final Score: {score}", True, TEXT_COLOR)
    restart_text = font.render("Press SPACE to restart!", True, TEXT_COLOR) # Changed to SPACE

    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 60))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 60))


# Draw title screen
def draw_title_screen():
    screen.fill(BACKGROUND)
    draw_background()
    title_text = title_font.render("Catch The Falling Stars!", True, TEXT_COLOR)
    subtitle_text = font.render("A Pygame Adventure", True, (200, 200, 255))
    instructions = [ "Use LEFT and RIGHT arrow keys to move your spaceship.",
                     "Catch falling stars to earn points!",
                     "Avoid asteroids or you'll lose a life!",
                     "Collect 5 stars to advance to the next level",
                     "",
                     "Press SPACE to start the game!"] # Changed to SPACE
    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 100))
    screen.blit(subtitle_text, (WIDTH//2 - subtitle_text.get_width()//2, 160))

    for i, line in enumerate(instructions):
        text = font.render(line, True, TEXT_COLOR)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, 240 + i * 40))

    draw_spaceship(WIDTH//2 - spaceship_width//2, 450)
    for i in range(5):
        draw_star(150 + i * 120, 500, 15)

# Reset game
def reset_game():
    global score, lives, level, stars_collected, stars_to_next_level, game_over
    global stars, asteroids, spaceship_x, spaceship_y, star_speed, asteroid_speed, star_spawn_timer, asteroid_spawn_timer

    score = 0
    lives = 3
    level = 1
    stars_collected = 0
    stars_to_next_level = 5 # Reset to initial level requirement
    game_over = False
    stars = [] # Clear lists
    asteroids = [] # Clear lists
    spaceship_x = WIDTH // 2 - spaceship_width // 2
    spaceship_y = HEIGHT - spaceship_height - 20
    star_speed = 4 # Reset speeds
    asteroid_speed = 5 # Reset speeds
    star_spawn_timer = 0
    asteroid_spawn_timer = 0
    # After reset, the game should go back to the main game loop, not title if restarting from game_over
    # If you want to go back to title, set title_screen = True here
    # Since the K_SPACE handler handles both, this reset just clears game state.

# Main game loop
running = True
# title_screen is already defined as True globally at the top
# game_over is already defined as False globally at the top

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False # Only place where running is set to False for quitting
        elif event.type == pygame.KEYDOWN:
            # Changed from K_RETURN to K_SPACE to match instructions
            if event.key == pygame.K_SPACE:
                if title_screen:
                    title_screen = False # Starts the game
                    print("Game started from title screen!")
                elif game_over:
                    reset_game() # Resets and continues game
                    print("Game reset from game over screen!")
            # Add other keyboard controls here if not already handled by pygame.key.get_pressed()
            # For example, if you want an ESCAPE key to quit instantly:
            # elif event.key == pygame.K_ESCAPE:
            #     running = False

    # --- Game State Management and Drawing ---
    if title_screen:
        draw_title_screen()
    elif game_over:
        draw_game_over()
    else: # This block runs when title_screen is False and game_over is False (i.e., playing the game)
        # Get key press for continuous movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and spaceship_x > 0:
            spaceship_x -= spaceship_speed
        if keys[pygame.K_RIGHT] and spaceship_x < WIDTH - spaceship_width:
            spaceship_x += spaceship_speed

        # Fill the background and draw background stars
        screen.fill(BACKGROUND)
        draw_background()

        # --- Object Spawning and Movement (Only when game is NOT over) ---
        # Spawn stars
        star_spawn_timer += 1
        if star_spawn_timer >= 30: # Spawn a star every 30 frames
            star_spawn_timer = 0
            star_size = random.randint(10, 20)
            # FIX: Changed "size": -star_size to "size": star_size
            stars.append({"x": random.randint(star_size, WIDTH - star_size), "y": star_size, "size": star_size, "speed": star_speed + random.uniform(-1.0, 1.0)})

        # Spawn asteroids
        asteroid_spawn_timer += 1
        if asteroid_spawn_timer >= 60: # Spawn an asteroid every 60 frames
            asteroid_spawn_timer = 0
            asteroid_size = random.randint(15, 25)
            asteroids.append({"x": random.randint(asteroid_size, WIDTH - asteroid_size), "y": -asteroid_size, "size": asteroid_size, "speed": asteroid_speed + random.uniform(-1.0, 1.0)})

        # Update and draw stars
        for star in stars[:]: # Iterate over a slice to safely remove items
            star["y"] += star["speed"]
            # Collision with spaceship
            # Ensure proper collision detection (using a simple bounding box check here)
            star_rect = pygame.Rect(star["x"] - star["size"], star["y"] - star["size"], star["size"] * 2, star["size"] * 2)
            spaceship_rect = pygame.Rect(spaceship_x, spaceship_y, spaceship_width, spaceship_height)

            if spaceship_rect.colliderect(star_rect): # Use Pygame's rect collision
                stars.remove(star)
                score += 10 * level
                stars_collected += 1
                if stars_collected >= stars_to_next_level:
                    level += 1
                    stars_collected = 0
                    stars_to_next_level += 2
                    star_speed += 0.5
                    asteroid_speed += 0.5
            # Object goes off-screen (should be a separate check, not an elif to collision)
            elif star["y"] > HEIGHT + star["size"]: # Check if bottom of star is off screen
                stars.remove(star)


        # Update and draw asteroids
        for asteroid in asteroids[:]: # Iterate over a slice to safely remove items
            asteroid["y"] += asteroid["speed"]
            # Collision with spaceship
            asteroid_rect = pygame.Rect(asteroid["x"] - asteroid["size"], asteroid["y"] - asteroid["size"], asteroid["size"] * 2, asteroid["size"] * 2)
            spaceship_rect = pygame.Rect(spaceship_x, spaceship_y, spaceship_width, spaceship_height)

            if spaceship_rect.colliderect(asteroid_rect): # Use Pygame's rect collision
                asteroids.remove(asteroid)
                lives -= 1
                if lives <= 0:
                    game_over = True # Set game_over to True
                    print("Game Over!") # Debugging print
                    # Clear remaining falling objects when game over
                    stars.clear()
                    asteroids.clear()
            # Object goes off-screen
            elif asteroid["y"] > HEIGHT + asteroid["size"]: # Check if bottom of asteroid is off screen
                asteroids.remove(asteroid)


        # Draw everything in the game state
        for star in stars:
            draw_star(star["x"], star["y"], star["size"])

        for asteroid in asteroids:
            draw_asteroid(asteroid["x"], asteroid["y"], asteroid["size"])

        draw_spaceship(spaceship_x, spaceship_y)
        draw_ui()


    # Update the display
    pygame.display.flip()

    # Control frame rate
    clock.tick(60)

pygame.quit()
sys.exit() 