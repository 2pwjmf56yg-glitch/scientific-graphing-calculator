import pygame
import math

pygame.init()

start_picked = False


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def draw_point(self, WIN, negative):
        #pygame.draw.line(WIN, DARK_GREY, (self.x, self.y), (self.x, 360), 2)
        if negative:
            shade = LIGHT_BLUE
        else:
            shade = WHITE

        pygame.draw.circle(WIN, shade, (self.x, self.y), 2)

    def draw_line(self, WIN):
        pygame.draw.line(WIN, DARKER_GREY, (self.x, self.y), (self.x, 360), 2)
    @staticmethod
    def grid(WIN):
        for i in range(0, WIDTH, WIDTH // 10):
            pygame.draw.line(WIN, DARK_GREY, (i, 0), (i, HEIGHT), 1)
        for i in range(0, HEIGHT, HEIGHT // 10):
            pygame.draw.line(WIN, DARK_GREY, (0, i), (WIDTH, i), 1)

        pygame.draw.line(WIN, RED, (0, HEIGHT * (3/5)), (WIDTH, HEIGHT * (3/5)), 1)
        
        

WIDTH, HEIGHT = 600, 600

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Integral Calculator")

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

shade = WHITE

def main2():
    points = []
    area = 0
    area_text = None
    speed = 2
    x_val = 0
    y_val = 0
    start_picked = False
    running = True
    clock = pygame.time.Clock()
    while running:
        clock.tick(60)
        WIN.fill(BLACK)
        
        Point.grid(WIN)



        num_font = pygame.font.SysFont("comicsans", 10)

        for i in range(0, WIDTH, WIDTH // 10):
            pygame.draw.line(WIN, LIGHT_GREY, (i, (HEIGHT * (3/5)) - 5), (i, (HEIGHT * (3/5)) + 5), 1)
            num_text = num_font.render(str(int(i / 10)), True, LIGHT_GREY)
            WIN.blit(num_text, (i - num_text.get_width() // 2, (HEIGHT * (3/5)) + 10))

        for i in range(0, HEIGHT, HEIGHT // 10):
            pygame.draw.line(WIN, LIGHT_GREY, (0, i), (5, i), 1)

        scale_font = pygame.font.SysFont("comicsans", 12)
        area_font = pygame.font.SysFont("comicsans", 20)

        scale_text = scale_font.render(f"{int(WIDTH / 10)}x{int(HEIGHT / 10)}", True, WHITE)
        if scale_text:
            WIN.blit(scale_text, (553, 5))

        if not start_picked:
            y_val = pygame.mouse.get_pos()[1]
            if (HEIGHT * (3/5)) - 8 <= y_val <= (HEIGHT * (3/5)) + 8:
                y_val = int(HEIGHT * (3/5))
            print((HEIGHT * (3/5)) - y_val)
            pygame.draw.circle(WIN, WHITE, (x_val, y_val), 5)      

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


            if event.type == pygame.MOUSEBUTTONDOWN:
                start_picked = True

        keys = pygame.key.get_pressed()

        if start_picked:
            
            if not area_text:
                if keys[pygame.K_UP] and y_val > 1 and x_val > 1 and not keys[pygame.K_LEFT]:
                    y_val -= speed

                if keys[pygame.K_DOWN] and y_val < HEIGHT - 1 and x_val > 1 and not keys[pygame.K_LEFT]:
                    y_val += speed

                if keys[pygame.K_RIGHT] and x_val < WIDTH - 1 and not keys[pygame.K_LEFT]:
                    x_val += speed

                if keys[pygame.K_LEFT] and x_val > 1:
                    #for point in points:
                        #if point.x >= x_val:
                            #points.remove(point)
                    x_val -= speed
                    y_val = points[-2].y
                    points = [point for point in points if point.x < x_val]
                    print("Point removed")

                pygame.draw.line(WIN, GREY, (x_val, 0), (x_val, HEIGHT), 2)

                if any(keys[key] for key in [
                    pygame.K_UP,
                    pygame.K_DOWN,
                    pygame.K_RIGHT
                ]) and not keys[pygame.K_LEFT]:
                    points.append(Point(x_val, y_val))
                    print(f"Point added: ({x_val}, {y_val})")
                    if x_val == 600:
                        current_x = None
                        for point in points:
                            if current_x == point.x:
                                continue
                            area += (2 * ((HEIGHT * (3/5)) - point.y))
                            print(f"Area: {round(area, 2) / 100}")
                            current_x = point.x

                        area_text = area_font.render(f"Area: {round(area, 2) / 100} Units", True, WHITE)
                  
        if area_text:
            WIN.blit(area_text, (10, 10))
                
        for point in points:
            negative = None
            if point.y > HEIGHT * (3/5):
                negative = True
            else:
                negative = False
            point.draw_line(WIN)

        Point.grid(WIN)

        for point in points:
            negative = None
            if point.y > HEIGHT * (3/5):
                negative = True
            else:
                negative = False   
            point.draw_point(WIN, negative)

        pygame.display.update()

    pygame.quit()
main2()