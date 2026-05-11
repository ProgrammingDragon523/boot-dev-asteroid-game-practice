import pygame
import sys

from constants import *
from logger import log_event, log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable,drawable)

    player = Player(x,y,PLAYER_RADIUS)

    shots = pygame.sprite.Group()
    Shot.containers = (shots,updatable,drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids,updatable,drawable)

    AsteroidField.containers = (updatable)
    AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for objSpr in asteroids:
            if objSpr.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shotSpr in shots:
                if objSpr.collides_with(shotSpr):
                    log_event("asteroid_shot")
                    objSpr.split()
                    shotSpr.kill()
        for sprite in drawable:
            sprite.draw(screen)
        
        
        pygame.display.flip()
        ticks = clock.tick(60)
        dt = ticks/1000


if __name__ == "__main__":
    main()
