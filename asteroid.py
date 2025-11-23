import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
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

        log_event("asteroid_split")

        rng = random.uniform(20, 50)

        velo_a = self.velocity.rotate(rng)
        velo_b = self.velocity.rotate(-rng)

        rad_new = self.radius - ASTEROID_MIN_RADIUS
        first = Asteroid(self.position.x, self.position.y, rad_new)
        first.velocity = velo_a * 1.2
        second = Asteroid(self.position.x, self.position.y, rad_new)
        second.velocity = velo_b * 1.2