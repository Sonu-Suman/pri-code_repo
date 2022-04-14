import pygame
import time
import random


size = 16


class Food:
    def __init__(self, surface):
        self.food = pygame.image.load("image/apple.png").convert()
        self.main_screen = surface
        self.x = random.randint(0, 49)*size
        self.y = random.randint(1, 37)*size

    def food_draw(self):
        self.main_screen.blit(self.food, (self.x, self.y))
        pygame.display.flip()

    def move(self):
        self.x = random.randint(0, 49)*size
        self.y = random.randint(1, 37)*size


class Snake:
    def __init__(self, surface, length):
        self.length = length
        self.main_screen = surface
        self.block = pygame.image.load("C:/Users/HP/vscode/project/pri-code-repo/image/stop.png").convert()
        self.x, self.y = [size]*length, [size]*length
        self.direction = 'down'


    def increase_length(self):
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)

    def draw(self):
        self.main_screen.fill((10, 10, 5))
        for i in range(self.length):
            self.main_screen.blit(self.block, (self.x[i], self.y[i]))
        pygame.display.flip()

    def move_left(self):
        self.direction = 'left'

    def move_right(self):
        self.direction = 'right'

    def move_up(self):
        self.direction = 'up'

    def move_down(self):
        self.direction = 'down'


    def walk(self):

        for i in range(self.length-1, 0, -1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]

        if self.direction == 'up':
            self.y[0] -= size

        if self.direction == 'down':
            self.y[0] += size

        if self.direction == 'left':
            self.x[0] -= size

        if self.direction == 'right':
            self.x[0] += size

        self.draw()


class Game:
    def __init__(self):
        pygame.init()

        self.surface = pygame.display.set_mode((808, 608))
        self.surface.fill((10, 10, 10))
        self.snake = Snake(self.surface, 2)
        self.snake.draw()
        self.apple = Food(self.surface)
        self.apple.food_draw()


    def is_Collision(self, x1, y1, x2, y2):
        if (x1 >= x2) and (x1 < x2 + size):
            if (y1 >= y2) and (y1 < y2 + size):
                return True
        return False


    def play(self):
        self.snake.walk()
        self.apple.food_draw()
        self.display_score()
        pygame.display.flip()

        # Snake eating with apple
        if self.is_Collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.snake.increase_length()
            self.apple.move()

        # Snake eating own body
        for i in range(3, self.snake.length):
            if self.is_Collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                raise Exception("Game Over!")


    def show_game_over(self):
        self.surface.fill((10, 10, 10))
        font = pygame.font.SysFont('arial', 36)
        line1 = font.render(f'Game Over! You Score: {self.snake.length-2}', True, (200, 20, 2))
        self.surface.blit(line1, (200, 300))
        line2 = font.render(f"To play again press Enter. To exit press Escape: {self.snake.length-2}", True, (2, 200, 2))
        self.surface.blit(line2, (100, 350))
        pygame.display.flip()


    def display_score(self):
        font = pygame.font.SysFont('arial', 36)
        score = font.render(f"Score: {self.snake.length-2}", True, (200, 200, 200))
        self.surface.blit(score, (690, 10))


    def reset(self):
        self.snake = Snake(self.surface, 2)
        self.apple = Food(self.surface)


    def run(self):
        running = True
        pause = False

        while running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        running = False

                    if event.key == pygame.K_KP_ENTER:
                        pause = False

                    if not pause:

                        if event.key == pygame.K_UP:
                            self.snake.move_up()

                        if event.key == pygame.K_DOWN:
                            self.snake.move_down()

                        if event.key == pygame.K_RIGHT:
                            self.snake.move_right()

                        if event.key == pygame.K_LEFT:
                            self.snake.move_left()

                elif event.type == pygame.QUIT:
                    running = False

            try:
                if not pause:
                   self.play()
            except Exception as e:
                self.show_game_over()
                pause = True
                self.reset()


            time.sleep(0.25)


if __name__ == '__main__':
    game = Game()
    game.run()
