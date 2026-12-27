from Simulation.Window.window import SimulationWindow

class Boat:
    def __init__(self, simWin:SimulationWindow):
        self.pos = (simWin.size[0]/2, simWin[1])
        angle = 0 #0 deg is up to the top of the screen

    def windEffect(self, wind):
        pass

    def autopilot(self):
        pass

