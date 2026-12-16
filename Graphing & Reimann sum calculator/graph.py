import pygame as pg
import parser as par

pg.init()

WIDTH, HEIGHT = 700,700

WIN = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption('graphing calculator')

BLACK = (0, 0, 0)
DARK_GREY = (64, 64, 64)
LIGHT_BLUE = (173, 170, 255)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

dx = 0.0005

def get_bounds():
    bound1 = int(input('lower bound from -15 to 35: '))
    bound2 = int(input('upper bound from -15 to 35: '))
    return bound1, bound2

def trapezoidal_sum(points,bound1,bound2):
    area = 0

    bound1 *= 1/dx
    bound2 *= 1/dx

    bound1 += 15 * 1/dx
    bound2 += 15 * 1/dx

    area += (dx/2)*(points[int(bound1)][1])
    print(f'area: {area}')

    while bound1 < bound2:
        area +=(dx/2)*(2*points[int(bound1)][1])
        print(f'area: {area}')
        bound1+=1
    
    area += (dx/2)*(points[int(bound2)][1]) 
    print(f'area: {area}')
    return round(area, 4)

def get_points(equation):
    points = []
    y = 0
    x = -15 
    current_equation = []
    while x <= 35:
        current_equation = [x if item == 'x' else item for item in equation]
        print(f'equation: {current_equation}')

        y = par.parse(current_equation).marissa()
        if not y is None and not isinstance(y, complex):
            points.append((x,y))
        

        x+=dx
    return points

def morph_points(points):

    visual_points = []

    for point in points:
        x = (point[0]*70)/5 + (700 / 10 * 3)
        y = (point[1]*-70)/5 + (700 / 10 * 7)
        if 0 < y < 700 and 0 < x < 700:
            visual_points.append((x,y))

    return visual_points

def draw_points(visual_points):
    i = 0
    while i < len(visual_points)-1:
        pg.draw.circle(WIN, WHITE, visual_points[i],1)   
        pg.draw.line(WIN, WHITE, visual_points[i], visual_points[i+1],1)
        
        i += 1
    


def initialize(equation):
    equation = par.tokenize(equation)
    print(f'tokenized equation: {equation}')
    points = get_points(equation)
    visual_points = morph_points(points)
    print(f'points: {points}')
    bound1, bound2 = get_bounds()
    
    area = trapezoidal_sum(points,bound1,bound2)

    return visual_points, bound1, bound2, area

def main():
    running = True

    clock = pg.time.Clock()
    print("pygame started")

    equation = input('your equation in terms of x: ')

    visual_points, bound1, bound2, area = initialize(equation)

    print(f'your equation in terms of x: {equation}')

    print(f'area from {bound1} to {bound2}: {area}')

    while running:
        clock.tick(60)       
        WIN.fill(BLACK)
        #grid
        ver = -1
        for i in range(0,WIDTH, int(WIDTH/10)):
            ver += 1
            
            pg.draw.line(WIN, DARK_GREY, (i, 0), (i, HEIGHT), 1) 
            
            if ver == 3:
                pg.draw.line(WIN, LIGHT_BLUE, (i, 0), (i, HEIGHT), 1)
    
        hor = -1
        for i in range(0, HEIGHT, int(HEIGHT/10)):
            hor += 1
            pg.draw.line(WIN, DARK_GREY, (0, i), (WIDTH, i), 1)
            if hor == 7:
                pg.draw.line(WIN, RED, (0, i), (WIDTH, i), 1)

        draw_points(visual_points)
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        pg.display.update()

    pg.quit()

