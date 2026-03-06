import pygame
import sys

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.screenRect = self.screen.get_rect()
        self.settings = Settings(self.screenRect.width, self.screenRect.height)
    
    @staticmethod
    def terminate():
        pygame.quit()
        sys.exit()
    
    def run(self):
        self._titleScreen()
        self._gameLoop()
    
    def _titleScreen(self):
        pass

    def _gameLoop(self):
        while True:
            self._handleEvents()
            self.screen.fill(self.settings.backgroundColor.color)
            pygame.display.update()

    def _handleEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Game.terminate()
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_ESCAPE:
                    Game.terminate()

class Settings:
    def __init__(self, screenWidth, screenHeight):

        # Screen scale
        self.baseScreenWidth = 320
        self.baseScreenHeight = 180
        self.screenWidth = screenWidth
        self.screenHeight = screenHeight
        self.widthScale = self.screenWidth / self.baseScreenWidth
        self.heightScale = self.screenHeight / self.baseScreenHeight

        # Colors
        self.backgroundColor = Color(8, 8, 8)

class Color:
    def __init__(self, red, green, blue):
        self._red = red
        self._green = green
        self._blue = blue
        self._color = (self.red, self.green, self.blue)
    
    @property
    def red(self):
        return self._red

    @property
    def green(self):
        return self._green
    
    @property
    def blue(self):
        return self._blue
    
    @property
    def color(self):
        return self._color
    
    @red.setter
    def red(self, other):
        self._red = other
    
    @green.setter
    def green(self, other):
        self._green = other
    
    @blue.setter
    def blue(self, other):
        self._blue = other

if __name__ == '__main__':
    game = Game()
    game.run()
