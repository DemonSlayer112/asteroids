import pygame
import random

import circleshape
import constants

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.position = pygame.Vector2(x, y)
    

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    

    def update(self, dt):
        self.position += self.velocity * dt
    

    def split(self):
        self.kill()

        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        
        new_angle = random.uniform(20, 50)
        dir1 = self.velocity.rotate(new_angle) * 1.2
        dir2 = self.velocity.rotate(-new_angle) * 1.2
        
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = dir1
        a2.velocity = dir2
        
