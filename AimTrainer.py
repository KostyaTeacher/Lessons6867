import pygame
import random

# Ініціалізація Pygame
pygame.init()

# Налаштування екрана
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer")
font = pygame.font.SysFont("Consolas", 24)
score_text = font.render("Влучань: 0", True, (0, 0, 0))
multiply_text = font.render("x1", True, (152, 152, 152))
# Кольори
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BACKGROUND = (225, 235, 245)
FRAME = (55, 100, 160)

# Початкові координати фігури
x, y = random.randint(50, WIDTH - 50), random.randint(120, HEIGHT - 50)
RADIUS = 30

# Змінні для таймера
start_time = pygame.time.get_ticks()
last_move_time = 0
MOVE_INTERVAL = 1000  # Інтервал у мілісекундах
hit_time = -200
hit_position = (x, y)
animation_color = RED

# Основний цикл гри
running = True
score = 0
multiply = 1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            distance = ((mouse_x - x) ** 2 + (mouse_y - y) ** 2) ** 0.5
            hit_time = pygame.time.get_ticks()
            if distance <= RADIUS:
                hit_position = (x, y)
                animation_color = GREEN
                score = score + (1 * multiply)
                score_text = font.render(f"Влучань: {score}", True, (0, 0, 0))
                if multiply >= 5:
                    multiply = 5
                else:
                    multiply = multiply + 1
                multiply_text = font.render(f"x{multiply}", True, (152, 152, 152))
            else:
                hit_position = (mouse_x, mouse_y)
                animation_color = RED
                multiply = 1
                multiply_text = font.render(f"x{multiply}", True, (152, 152, 152))



    # Записуємо в змінну поточний час
    current_time = pygame.time.get_ticks()

    # Переміщуємо фігуру у випадкове місце щосекунди
    if current_time - last_move_time >= MOVE_INTERVAL:
        x, y = random.randint(50, WIDTH - 50), random.randint(120, HEIGHT - 50)
        last_move_time = current_time

    # Очищаємо екран і малюємо нову фігурку

    screen.fill(BACKGROUND)

    # Ігрове поле та його рамка
    pygame.draw.rect(screen, WHITE, (10, 76, 480, 414))
    pygame.draw.rect(screen, FRAME, (10, 76, 480, 414), 3)

    # Фон і рамки для лічильників
    pygame.draw.rect(screen, WHITE, (10, 10, 220, 56))
    pygame.draw.rect(screen, FRAME, (10, 10, 220, 56), 2)
    pygame.draw.rect(screen, WHITE, (240, 10, 65, 56))
    pygame.draw.rect(screen, FRAME, (240, 10, 65, 56), 2)
    pygame.draw.rect(screen, WHITE, (315, 10, 175, 56))
    pygame.draw.rect(screen, FRAME, (315, 10, 175, 56), 2)

    target_color = RED
    if current_time - hit_time < 200 and animation_color == GREEN and hit_position == (x, y):
        target_color = GREEN
    pygame.draw.circle(screen, target_color, (x, y), RADIUS)

    # Коротка анімація кліку: кільце збільшується протягом 200 мс
    if current_time - hit_time < 200:
        animation_radius = RADIUS + (current_time - hit_time) // 20
        pygame.draw.circle(screen, animation_color, hit_position, animation_radius, 3)

    screen.blit(score_text, (20, 24))
    screen.blit(multiply_text, (255, 24))

    elapsed_time = (current_time - start_time) // 1000
    time_text = font.render(f"Час: {elapsed_time} с", True, (0, 0, 0))
    screen.blit(time_text, (325, 24))

    pygame.display.flip()  # Оновлюємо екран

pygame.quit()
