import pygame 
from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien from a fleet"""

    def __init__(self, ai_game):
        """Initalize an alien w/ starting position"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load("images/alien.bmp")
        self.image = pygame.transform.scale(self.image, (50,70))
        self.rect = self.image.get_rect()


        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def update(self):
        """Move the alien left or right"""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x 

    def check_edges(self):
        """Return true if alien reached edge"""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)



