import pygame
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake game")
clock = pygame.time.Clock()

# game variables

score = 0
game_over = False
font = pygame.font.SysFont("Arial", 24)

# snake
snake_size = 20
snake_body = [[400,300],[380,300],[360,300]]
direction = "RIGHT"
snake_color = (50, 255, 50)
base_snake_speed = 20


# obstacles
obstacle_size = 20
obstacles = []
def spawn_obstacles():
    global obstacles
    obstacles = []
    for _ in range(5):
        x = random.randint(0, WIDTH - obstacle_size)
        y = random.randint(50, HEIGHT - obstacle_size)
        length = random.randint(3, 7)  # 3 to 7 blocks
        width = random.randint(1, 4)  # 1 for horizontal, 4 for vertical
        obstacles.append(pygame.Rect(x, y, length * obstacle_size, width * obstacle_size))

obstacle_color = (128, 128, 128)
spawn_obstacles()

# food
food_size = 20
def spawn_food():
    while True:
        x = random.randint(0, WIDTH - food_size)
        y = random.randint(0, HEIGHT - food_size)
        food_rect = pygame.Rect(x, y, food_size, food_size)
        # Check if food overlaps with any obstacle
        collision = False
        for obstacle in obstacles:
            if food_rect.colliderect(obstacle):
                collision = True
                break
        if not collision:
            return food_rect

food_color = (255, 50, 50)
food_rect = spawn_food()
yellow_food_rect = None



def reset_game():
    global snake_body, direction, score, game_over, food_rect, yellow_food_rect, obstacles
    snake_body = [[400,300],[380,300],[360,300]]
    direction = "RIGHT"
    score = 0
    game_over = False
    food_rect = spawn_food()
    yellow_food_rect = None
    spawn_obstacles()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and direction != "RIGHT":
                direction = "LEFT"
        if keys[pygame.K_RIGHT] and direction != "LEFT":
                direction = "RIGHT"
        if keys[pygame.K_UP] and direction != "DOWN":
                direction = "UP"
        if keys[pygame.K_DOWN] and direction != "UP":
                direction = "DOWN"

        # Calculate current speed based on score
        current_speed = base_snake_speed

        # Spawn yellow food when score exceeds 150
        if score > 150 and yellow_food_rect is None:
            while True:
                x = random.randint(0, WIDTH - food_size)
                y = random.randint(0, HEIGHT - food_size)
                yellow_food_rect = pygame.Rect(x, y, food_size, food_size)
                # Make sure yellow food doesn't spawn on regular food or obstacles
                collision = False
                if yellow_food_rect.colliderect(food_rect):
                    collision = True
                for obstacle in obstacles:
                    if yellow_food_rect.colliderect(obstacle):
                        collision = True
                        break
                if not collision:
                    break

        # Move snake
        new_head = list(snake_body[0])

        # Collision with walls
        if new_head[0] < 0:
            game_over = True
        if new_head[0] >= WIDTH:
            game_over = True
        if new_head[1] < 0:
            game_over = True
        if new_head[1] >= HEIGHT:
            game_over = True

        # Collision with self
        for segment in snake_body[1:]:
            if new_head == segment:
                game_over = True

        # Collision with obstacles
        head_rect = pygame.Rect(new_head[0], new_head[1], snake_size, snake_size)
        for obstacle in obstacles:
            if head_rect.colliderect(obstacle):
                game_over = True

        if direction == "LEFT" and snake_body[0][0] > 0:
            new_head[0] -= current_speed
        if direction == "RIGHT" and snake_body[0][0] < WIDTH - snake_size:
            new_head[0] += current_speed
        if direction == "UP" and snake_body[0][1] > 0:
            new_head[1] -= current_speed 
        if direction == "DOWN" and snake_body[0][1] < HEIGHT - snake_size:
            new_head[1] += current_speed


        snake_body.insert(0, new_head)
        snake_body.pop()

        # Collision detection with red food
        if head_rect.colliderect(food_rect):
            food_rect = spawn_food()
            snake_body.append(snake_body[-1])
            score += 25

        # Collision detection with yellow food (double points)
        if yellow_food_rect and head_rect.colliderect(yellow_food_rect):
            yellow_food_rect = None
            snake_body.append(snake_body[-1])
            score += 10

    screen.fill((0, 0, 0))

    for segment in snake_body:
        pygame.draw.rect(screen, snake_color, (segment[0], segment[1], snake_size, snake_size))
    pygame.draw.rect(screen, food_color, food_rect, border_radius=25)

    # Draw yellow food if it exists
    if yellow_food_rect:
        pygame.draw.rect(screen, (255, 255, 0), yellow_food_rect, border_radius=25)

    # Draw obstacles
    for obstacle in obstacles:
        pygame.draw.rect(screen, obstacle_color, obstacle)

    # Debugging
    head_text = font.render(f"Head: {snake_body[0]}", True, (255, 255, 255))
    screen.blit(head_text, (10, 40))

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    if game_over:
        game_over_text = font.render("Game Over! Press R to restart", True, (255, 255, 255))
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2))
        

    pygame.display.flip()
    clock.tick(15)
pygame.quit()
