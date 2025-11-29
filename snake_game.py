import pygame
import sys
import random

pygame.init()

white = (255, 255, 255) 
black = (0,0,0) 
red = (255,0,0) 
green = (0,255,0)
bg_color = (20, 20, 20)


box_len = 720
box_height = 480

snake_speed = 15

game_window = pygame.display.set_mode((box_len, box_height))
pygame.display.set_caption("Snake Game")

timer = pygame.time.Clock()

snake_pos = [100, 50]

snake_body = [[100, 50],
              [90,50],
              [80,50],
              [70,50] ]

food_pos = [random.randrange(1, (box_len//10)) * 10, 
            random.randrange(1, (box_height//10)) * 10]

food_spawn = True

direction = "RIGHT"
change_to = direction

score = 0

def show_score():
    font = pygame.font.SysFont('Arial', 28)
    score_surface = font.render(f"Score : {score}", True, white)
    game_window.blit(score_surface, (10, 10))


def draw_snake(snake_body):
    for i, pos in enumerate(snake_body):
        if i == 0:  # Head
            pygame.draw.circle(game_window, red,
                               (pos[0] + 5, pos[1] + 5), 7)
            # Eyes
            pygame.draw.circle(game_window, white,
                               (pos[0] + 3, pos[1] + 3), 2)
            pygame.draw.circle(game_window, white,
                               (pos[0] + 7, pos[1] + 3), 2)
        elif i == len(snake_body) - 1:  # Tail
            pygame.draw.circle(game_window, red,
                               (pos[0] + 5, pos[1] + 5), 3)
        else:
            pygame.draw.circle(game_window, red,
                               (pos[0] + 5, pos[1] + 5), 5)


def game_over():
    font_big = pygame.font.SysFont('Arial', 40)
    font_small = pygame.font.SysFont('Arial', 26)
    msg = font_big.render("You Lost!", True, red)
    msg2 = font_small.render("Press C to play again or Q to quit", True, white)

    game_window.blit(msg, (box_len // 2 - 80, box_height // 2 - 50))
    game_window.blit(msg2, (box_len // 2 - 160, box_height // 2 + 10))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_c:
                    main()


def main():
    global direction, change_to, snake_pos, snake_body, fruit_position, fruit_spawn, score

    direction = 'RIGHT'
    change_to = direction
    snake_pos = [100, 50]
    snake_body = [[100, 50], [90, 50], [80, 50]]
    fruit_position = [random.randrange(1, (box_len // 10)) * 10,
                      random.randrange(1, (box_height // 10)) * 10]
    fruit_spawn = True
    score = 0

    while True:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    change_to = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    change_to = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    change_to = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    change_to = 'RIGHT'

        direction = change_to

        if direction == 'UP':
            snake_pos[1] -= 10
        if direction == 'DOWN':
            snake_pos[1] += 10
        if direction == 'LEFT':
            snake_pos[0] -= 10
        if direction == 'RIGHT':
            snake_pos[0] += 10


        if snake_pos[0] >= box_len:
            snake_pos[0] = 0
        elif snake_pos[0] < 0:
            snake_pos[0] = box_len - 10

        if snake_pos[1] >= box_height:
            snake_pos[1] = 0
        elif snake_pos[1] < 0:
            snake_pos[1] = box_height - 10


        snake_body.insert(0, list(snake_pos))

        if snake_pos[0] == fruit_position[0] and snake_pos[1] == fruit_position[1]:
            score += 10
            fruit_spawn = False
        else:
            snake_body.pop()
    

        if not fruit_spawn:
            fruit_position = [random.randrange(1, (box_len // 10)) * 10,
                              random.randrange(1, (box_height // 10)) * 10]
        fruit_spawn = True


        game_window.fill(bg_color)


        draw_snake(snake_body)
        pygame.draw.circle(game_window, green,
                           (fruit_position[0] + 5, fruit_position[1] + 5), 5)
    

        for block in snake_body[1:]:
            if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
                game_over()

        
        show_score()


        pygame.display.update()


        timer.tick(snake_speed)


if __name__ == '__main__':
    main()
