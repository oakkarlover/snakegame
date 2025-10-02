import pygame
import random
import time

# Initialize Pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (50, 153, 213)
YELLOW = (255, 255, 102)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

# Display
WIDTH = 640
HEIGHT = 480
dis = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game - Python Portfolio')

clock = pygame.time.Clock()
snake_block = 20
snake_speed = 12

# Fonts
score_font = pygame.font.SysFont("comicsansms", 30)
msg_font = pygame.font.SysFont("bahnschrift", 25)

# Functions
def show_score(score):
    value = score_font.render("Score: " + str(score), True, YELLOW)
    dis.blit(value, [10, 10])

def draw_snake(snake_list):
    for idx, block in enumerate(snake_list):
        color = GREEN if idx == len(snake_list)-1 else ORANGE
        pygame.draw.rect(dis, color, [block[0], block[1], snake_block, snake_block])
        pygame.draw.rect(dis, BLACK, [block[0], block[1], snake_block, snake_block], 1) # border

def message(msg, color, y_displace=0):
    mesg = msg_font.render(msg, True, color)
    dis.blit(mesg, [WIDTH / 6, HEIGHT / 3 + y_displace])

def game_loop():
    game_over = False
    game_close = False

    x = WIDTH / 2
    y = HEIGHT / 2
    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    foodx = round(random.randrange(0, WIDTH - snake_block) / 20.0) * 20.0
    foody = round(random.randrange(0, HEIGHT - snake_block) / 20.0) * 20.0

    while not game_over:
        while game_close:
            dis.fill(PURPLE)
            message("You Lost! Press C-Play Again or Q-Quit", RED)
            show_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = snake_block
                    x_change = 0

        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        x += x_change
        y += y_change
        dis.fill(BLUE)

        pygame.draw.rect(dis, RED, [foodx, foody, snake_block, snake_block])
        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_list)
        show_score(snake_length - 1)

        pygame.display.update()

        if x == foodx and y == foody:
            foodx = round(random.randrange(0, WIDTH - snake_block) / 20.0) * 20.0
            foody = round(random.randrange(0, HEIGHT - snake_block) / 20.0) * 20.0
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Start the game
game_loop()
