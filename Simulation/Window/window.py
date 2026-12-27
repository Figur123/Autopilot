import pygame
#from Src.Snake.snake import Snake
#from Src.Fruits.fruits import Fruits
class SimulationWindow:

    def __init__(self):
        #window stuff
        self.width = 100
        self.height = 100

        self.flags = pygame.HWSURFACE | pygame.DOUBLEBUF | pygame.RESIZABLE
        self.window = pygame.display.set_mode((self.width, self.height),self.flags, vsync=1)
        self.clock = pygame.time.Clock()

        pygame.display.set_caption("autopilot")
        

    def quit(self):
        pygame.quit()

    def resize(self, event):
        self.width, self.height = event.w, event.h
        #self.window = pygame.display.set_mode((self.width, self.height), self.flags, vsync=1)
    
    def draw_Boat(self, Boat):
        pass

    """
    def draw_snake(self, snake:Snake):
        width =  int(self.grid_size * 0.9)
        height = width
        for pos in snake.snakePossitions:
            rect = pygame.Rect(int(pos[0]*self.grid_size), int(pos[1]*self.grid_size), width, height)
            pygame.draw.rect(self.window, color="red", rect = rect)

    def draw_fruits(self, fruits:Fruits):
        width = int(self.grid_size * 0.9)
        height = width
        for pos in fruits.fruit_coords:
            rect = pygame.Rect(int(pos[0])*self.grid_size, int(pos[1]*self.grid_size), width, height)
            pygame.draw.rect(self.window, color="green", rect = rect)
    """
    def flip_window(self):
        pygame.display.flip()
        self.window.fill(color='black')

            
        
        
