import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"White",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt 

    def split(self):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            opp_angle = -1*angle
            aster1_velocity = self.velocity.rotate(angle)
            aster2_velocity = self.velocity.rotate(opp_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            split_1 = Asteroid(self.position[0],self.position[1],new_radius)
            split_1.velocity = aster1_velocity*1.2
            split_2 = Asteroid(self.position[0],self.position[1],new_radius)
            split_2.velocity = aster2_velocity
        else:
            return