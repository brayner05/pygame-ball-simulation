import random
import pygame
import constants
from ball import Ball

running = False
simulation_speed = 1.0
balls = []


def random_direction():
    direction_x = random.choice((-1, 1))
    direction_y = random.choice((-1, 1))
    direction = pygame.Vector2(direction_x, direction_y).normalize()
    return direction


def add_ball():
    mouse_pos = pygame.mouse.get_pos()
    new_ball_pos = pygame.Vector2(mouse_pos)
    direction = random_direction()
    balls.append(Ball(new_ball_pos, direction, constants.INITIAL_BALL_RADIUS))


def process_events():
    global running, simulation_speed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONUP:
            add_ball()
        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            simulation_speed += constants.DELTA_SPEED


def update():
    for ball in balls:
        ball.position += simulation_speed * ball.direction
        if ball.is_at_edge_x():
            ball.bounce_x()
            ball.next_colour()
        if ball.is_at_edge_y():
            ball.bounce_y()
            ball.next_colour()


def main():
    global simulation_speed, running

    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((constants.WINDOW_WIDTH, constants.WINDOW_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    balls.append(Ball(pygame.Vector2(100, 100), pygame.Vector2(1, 1).normalize(), constants.INITIAL_BALL_RADIUS))

    while running:
        process_events()
        update()

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")

        # RENDER YOUR GAME HERE
        for ball in balls:
            colour = constants.COLOURS[ball.current_colour]
            pygame.draw.circle(screen, colour, ball.position, ball.radius)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()


if __name__ == '__main__':
    main()
