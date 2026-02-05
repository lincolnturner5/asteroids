from circleshape import *

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        self.screen = screen
        self.color = "white"
        return pygame.draw.circle(self.screen, self.color, self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt