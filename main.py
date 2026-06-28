import pygame
import random
import sys
from settings import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)


def load_high_score():
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except:
        return 0


def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))


def draw_text(text, font_obj, color, x, y):
    img = font_obj.render(text, True, color)
    screen.blit(img, (x, y))


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, PURPLE, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, PURPLE, (0, y), (WIDTH, y))


def draw_ball(pos):
    pygame.draw.circle(
        screen,
        YELLOW,
        (pos[0] + CELL_SIZE // 2,
         pos[1] + CELL_SIZE // 2),
        CELL_SIZE // 2,
    )


def random_position():
    x = random.randrange(0, WIDTH, CELL_SIZE)
    y = random.randrange(0, HEIGHT, CELL_SIZE)
    return [x, y]


def start_screen():
    while True:
        screen.fill(BLUE)

        draw_text(
            "SNAKE GAME",
            big_font,
            WHITE,
            220,
            180,
        )

        draw_text(
            "Press ENTER to Start",
            font,
            WHITE,
            260,
            300,
        )

        draw_text(
            "Press ESC to Exit",
            font,
            WHITE,
            280,
            350,
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def game_over_screen(score):
    while True:
        screen.fill(BLACK)

        draw_text(
            "GAME OVER",
            big_font,
            RED,
            220,
            180,
        )

        draw_text(
            f"Score: {score}",
            font,
            WHITE,
            320,
            300,
        )

        draw_text(
            "Press R to Restart",
            font,
            WHITE,
            260,
            360,
        )

        draw_text(
            "Press ESC to Exit",
            font,
            WHITE,
            280,
            410,
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def game():
    snake = [[200, 200]]
    direction = "RIGHT"

    food = random_position()

    score = 0
    speed = FPS

    high_score = load_high_score()

    paused = False

    while True:
        clock.tick(speed)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_p:
                    paused = not paused

                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"

                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"

                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        if paused:
            draw_text(
                "PAUSED",
                big_font,
                WHITE,
                WIDTH // 2 - 120,
                HEIGHT // 2,
            )
            pygame.display.update()
            continue

        head = snake[0].copy()

        if direction == "UP":
            head[1] -= CELL_SIZE

        elif direction == "DOWN":
            head[1] += CELL_SIZE

        elif direction == "LEFT":
            head[0] -= CELL_SIZE

        elif direction == "RIGHT":
            head[0] += CELL_SIZE

        if (
            head[0] < 0
            or head[0] >= WIDTH
            or head[1] < 0
            or head[1] >= HEIGHT
        ):
            break

        if head in snake:
            break

        snake.insert(0, head)

        if head == food:
            score += 10
            speed = FPS + score // 20
            food = random_position()
        else:
            snake.pop()

        screen.fill(BLUE)
        draw_grid()

        draw_ball(food)

        for block in snake:
            pygame.draw.rect(
                screen,
                GREEN,
                (
                    block[0],
                    block[1],
                    CELL_SIZE,
                    CELL_SIZE,
                ),
                border_radius=6,
            )

        if score > high_score:
            high_score = score
            save_high_score(high_score)

        draw_text(
            f"Score: {score}",
            font,
            WHITE,
            10,
            10,
        )

        draw_text(
            f"High Score: {high_score}",
            font,
            WHITE,
            560,
            10,
        )

        pygame.display.update()

    game_over_screen(score)


while True:
    start_screen()
    game()