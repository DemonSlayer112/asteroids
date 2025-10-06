from sys import exit
import pygame
import asteroid
import asteroidfield
import player
import shot
import constants

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    
    
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0
    BLACK = (0,0,0)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)

    user = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_spawner = asteroidfield.AsteroidField()

    
    while (True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for thing in asteroids:
            if thing.collision(user):
                if not constants.CHEAT:
                    print("Game Over!")
                    exit()
            for beam in shots:
                if thing.collision(beam):
                    if constants.CHEAT:
                        thing.kill()
                    else:
                        thing.split()
                    beam.kill()
        screen.fill(BLACK)
        for thing in drawable:
            thing.draw(screen)
        # drawable.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
