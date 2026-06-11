from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)

            r1 = self.velocity.rotate(angle)
            r2 = self.velocity.rotate(-angle)

            newradius = self.radius - ASTEROID_MIN_RADIUS

            a1 = Asteroid(self.position.x,self.position.y,newradius)
            a2 = Asteroid(self.position.x,self.position.y,newradius)

            a1.velocity = (r1 * 1.2)
            a2.velocity = (r2 * 1.2)