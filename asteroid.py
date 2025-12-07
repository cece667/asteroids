from circleshape import CircleShape, pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.line_width = LINE_WIDTH

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=self.line_width)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        print("Splitting asteroid")
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            rotate1 = self.velocity.rotate(angle)
            rotate2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = rotate1 * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2.velocity = rotate2 * 1.2