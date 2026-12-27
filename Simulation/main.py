from Window.window import SimulationWindow
import pygame

window = SimulationWindow()

while window.running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            window.quit()
        if event.type == pygame.VIDEORESIZE:
            window.size = event.size
            #print("new window size = ", window.size)

    
    

        
