
import pygame
from random import randint, choice

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


class GameObject:
    """Игровой объект на экране."""

    def __init__(self, body_color=None):
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = body_color

    def draw(self):
        """Подготовка метода отрисовки объектов."""


class Apple(GameObject):
    """Класс Яблоко."""

    def __init__(self, snake_instance=None, body_color=APPLE_COLOR):
        super().__init__(body_color)
        self.randomize_position(snake_instance)

    def randomize_position(self, snake_instance):
        """Определение позиции яблока."""
        default_position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        if snake_instance is not None:
            occupied_positions = set(snake_instance.positions)
        else:
            occupied_positions = set()

        self.position = (randint(0, (GRID_WIDTH - 1)) * GRID_SIZE,
                         randint(0, (GRID_HEIGHT - 1)) * GRID_SIZE)

        while (self.position in occupied_positions
               or self.position == default_position):
            self.position = (randint(0, (GRID_WIDTH - 1)) * GRID_SIZE,
                             randint(0, (GRID_HEIGHT - 1)) * GRID_SIZE)

        return self.position

    def draw(self):
        """Отрисовка яблока."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Класс Змейка."""

    def __init__(self, body_color=SNAKE_COLOR):
        super().__init__(body_color)
        self.reset()
        self.direction = RIGHT

    def move(self):
        """Определение движения Змейки."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction
        new_head = ((head_x + dx * GRID_SIZE) % SCREEN_WIDTH,
                    (head_y + dy * GRID_SIZE) % SCREEN_HEIGHT)
        list.insert(self.positions, 0, new_head)
        if len(self.positions) > self.lenght:
            self.last = list.pop(self.positions, -1)

    def get_head_position(self):
        """Получение позиции головы Змейки."""
        return self.positions[0]

    def reset(self):
        """Сброс Змейки после столкновения с собой."""
        self.lenght = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = choice([UP, DOWN, RIGHT, LEFT])
        self.next_direction = None
        self.last = None

    def draw(self):
        """Отрисовка Змейки."""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
        # отрисовка головы Змейки
        head_rect = pygame.Rect(
            self.get_head_position(), (GRID_SIZE, GRID_SIZE)
        )
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)
        # затирание последнего сегмента
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def update_direction(self):
        """Обновление направления после нажатия на кнопку."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None


def handle_keys(game_object):
    """Обработка действий пользователя."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Основной игровой цикл."""
    pygame.init()

    snake = Snake()
    apple = Apple(snake)

    while True:
        handle_keys(snake)
        snake.update_direction()
        apple.draw()
        snake.move()
        # Проверяем столкновение змейки с яблоком и с собой
        snake_head = snake.get_head_position()
        if snake_head == apple.position:
            snake.lenght += 1
            apple.randomize_position(snake)
        if snake_head in snake.positions[1:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)
        snake.draw()

        clock.tick(SPEED)
        pygame.display.update()


if __name__ == '__main__':
    main()
