from logger import log_event
import random
from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        self.screen = screen
        self.color = "white"
        return pygame.draw.circle(self.screen, self.color, self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            smaller_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position[0], self.position[1], smaller_radius)
            asteroid2 = Asteroid(self.position[0], self.position[1], smaller_radius)
            asteroid1.velocity = self.velocity.rotate(random_angle) * 1.2
            asteroid2.velocity = self.velocity.rotate(-random_angle) * 1.2
