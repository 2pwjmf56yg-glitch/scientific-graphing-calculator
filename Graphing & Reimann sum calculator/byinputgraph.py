import pygame
import byInput


pygame.init()

WIDTH, HEIGHT = 700, 700

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Graphing Calculator")

GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (128, 128, 128)
DARK_GREY = (64, 64, 64)
RED = (255, 0, 0)
LIGHT_BLUE = (173, 170, 255)
LIGHT_RED = (255, 173, 170)
LIGHT_GREY = (200, 200, 200)
DARK_GREY = (64, 64, 64)
DARKER_GREY = (32, 32, 32)

def main3():

    running = True
    x_pos = 0

    clock = pygame.time.Clock()
    print("Pygame started")

    byInput.main1()
    while running:
        clock.tick(60)
        WIN.fill(BLACK)
        
        num_font = pygame.font.SysFont("comicsans", 15)  
        num_text = None  
        
        ver = -1
        for i in range(0,WIDTH, int(WIDTH/10)):
            ver += 1
            
            pygame.draw.line(WIN, DARK_GREY, (i, 0), (i, HEIGHT), 1) 
            
            if ver == 3:
                pygame.draw.line(WIN, LIGHT_BLUE, (i, 0), (i, HEIGHT), 1)
        
        for j in range(-15, 30, 5):
            for i in range(WIDTH*-1, 0, int(WIDTH / 10)):
                num_font = pygame.font.SysFont("comicsans", 15)  
                num_text = num_font.render(str(j), True, WHITE)
                WIN.blit(num_text, (int(i*-1), int(HEIGHT)))
    
        hor = -1
        for i in range(0, HEIGHT, int(HEIGHT/10)):
            hor += 1
    
    
            pygame.draw.line(WIN, DARK_GREY, (0, i), (WIDTH, i), 1)
            if hor == 7:
                pygame.draw.line(WIN, RED, (0, i), (WIDTH, i), 1)
        pint = 0
        
        for point in byInput.visual_points:
            #pygame.draw.circle(WIN, WHITE, point, 2)
            if pint + 1 < len(byInput.visual_points):
                pygame.draw.line(WIN, WHITE, (float(byInput.visual_points[pint][0])-1, byInput.visual_points[pint][1]), byInput.visual_points[pint + 1], 2)

            pint += 1
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main3()
        