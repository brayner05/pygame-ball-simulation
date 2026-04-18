import pygame
import constants

class Ball:

    def __init__(self, position: pygame.Vector2, direction: pygame.Vector2, radius: float):
        self.position = position
        self.direction = direction
        self.radius = radius
        self.current_colour = 0

    def is_at_edge_x(self):
        is_at_left_edge = self.position.x - self.radius <= 0
        is_at_right_edge = self.position.x + self.radius >= constants.WINDOW_WIDTH
        return is_at_left_edge or is_at_right_edge

    def is_at_edge_y(self):
        is_at_top_edge = self.position.y - self.radius <= 0
        is_at_bottom_edge = self.position.y + self.radius >= constants.WINDOW_HEIGHT
        return is_at_top_edge or is_at_bottom_edge

    def next_colour(self):
        self.current_colour = (self.current_colour + 1) % len(constants.COLOURS)

    def bounce_x(self):
        self.direction.x = -self.direction.x

    def bounce_y(self):
        self.direction.y = -self.direction.y
