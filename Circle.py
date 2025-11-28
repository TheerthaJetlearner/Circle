import pygame
pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill((255,255,255))

class circle():
    
    def __init__(self,pos,color,radius,width):
        self.pos = pos
        self.color = color
        self.radius = radius
        self.width = width
        self.surface = screen

    def draw(self):

        pygame.draw.circle(self.surface, self.color, self.pos, self.radius, self.width)

pygame.display.update()

circ = circle((300,220),"green", 100, 90)

circ.draw()
