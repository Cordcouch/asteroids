import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)

            movement_new_asteroid_a = self.velocity.rotate(angle)
            movement_new_asteroid_b = self.velocity.rotate(-angle)

            radius_new_asteroids = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid_a = Asteroid(self.position[0], self.position[1], radius_new_asteroids)
            new_asteroid_b = Asteroid(self.position[0], self.position[1], radius_new_asteroids)

            new_asteroid_a.velocity = movement_new_asteroid_a * 1.2
            new_asteroid_b.velocity = movement_new_asteroid_b * 1.2