import pygame as p
import random

p.init()
p.mixer.init()

# Colors
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)
green = (0, 180, 0)
dark_green = (0, 120, 0)
button_color = (50, 150, 50)
button_hover = (80, 180, 80)
button_text_color = white
game_over_sound = p.mixer.Sound("game-over-31-179699.mp3")
eating_sound = p.mixer.Sound("eating-chips-81092.mp3")


screen_width = 800
screen_height = 600

window = p.display.set_mode((screen_width, screen_height))
p.display.set_caption("SnakeByNutan")

clock = p.time.Clock()
font = p.font.SysFont(None, 30)
fps = 60

# Create snake image surface (green textured block)
snake_size = 15
snake_img = p.Surface((snake_size, snake_size))
snake_img.fill(green)
p.draw.rect(snake_img, dark_green, (2, 2, snake_size - 4, snake_size - 4))

# Create food image surface (red circle)
food_size = 15
food_img = p.Surface((food_size, food_size), p.SRCALPHA)
p.draw.circle(food_img, red, (food_size // 2, food_size // 2), food_size // 2)

# Button helper function
def draw_button(win, rect, text, mouse_pos):
    x, y, w, h = rect
    if x < mouse_pos[0] < x + w and y < mouse_pos[1] < y + h:
        p.draw.rect(win, button_hover, rect)
    else:
        p.draw.rect(win, button_color, rect)
    text_render = font.render(text, True, button_text_color)
    text_rect = text_render.get_rect(center=(x + w // 2, y + h // 2))
    win.blit(text_render, text_rect)

def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    window.blit(screen_text, [x, y])

def plot_snk(win, snk_img, snk_lst):
    for x, y in snk_lst:
        win.blit(snk_img, (x, y))

def welcome():
    exit_game = False
    while not exit_game:
        window.fill(black)
        mouse_pos = p.mouse.get_pos()

        text_screen("Welcome to Nutan Snakes Game", green, 250, 200)

        start_btn = (320, 300, 160, 50)
        exit_btn = (320, 370, 160, 50)

        draw_button(window, start_btn, "Start Game", mouse_pos)
        draw_button(window, exit_btn, "Exit", mouse_pos)

        for event in p.event.get():
            if event.type == p.QUIT:
                exit_game = True
            if event.type == p.MOUSEBUTTONDOWN:
                if start_btn[0] < mouse_pos[0] < start_btn[0] + start_btn[2] and start_btn[1] < mouse_pos[1] < start_btn[1] + start_btn[3]:
                    level_screen()
                    return
                if exit_btn[0] < mouse_pos[0] < exit_btn[0] + exit_btn[2] and exit_btn[1] < mouse_pos[1] < exit_btn[1] + exit_btn[3]:
                    exit_game = True

        p.display.update()
        clock.tick(fps)

    p.quit()
    quit()

def level_screen():
    exit_level = False
    selected_level = None
    while not exit_level:
        window.fill(black)
        mouse_pos = p.mouse.get_pos()
        text_screen("Select Level (Snake Speed)", green, 270, 150)

        easy_btn = (300, 250, 200, 50)
        med_btn = (300, 320, 200, 50)
        hard_btn = (300, 390, 200, 50)
        back_btn = (10, 10, 100, 40)

        draw_button(window, easy_btn, "Easy (Speed: 5)", mouse_pos)
        draw_button(window, med_btn, "Medium (Speed: 10)", mouse_pos)
        draw_button(window, hard_btn, "Hard (Speed: 15)", mouse_pos)
        draw_button(window, back_btn, "Back", mouse_pos)

        for event in p.event.get():
            if event.type == p.QUIT:
                p.quit()
                quit()
            if event.type == p.MOUSEBUTTONDOWN:
                if easy_btn[0] < mouse_pos[0] < easy_btn[0] + easy_btn[2] and easy_btn[1] < mouse_pos[1] < easy_btn[1] + easy_btn[3]:
                    selected_level = 5
                    exit_level = True
                elif med_btn[0] < mouse_pos[0] < med_btn[0] + med_btn[2] and med_btn[1] < mouse_pos[1] < med_btn[1] + med_btn[3]:
                    selected_level = 10
                    exit_level = True
                elif hard_btn[0] < mouse_pos[0] < hard_btn[0] + hard_btn[2] and hard_btn[1] < mouse_pos[1] < hard_btn[1] + hard_btn[3]:
                    selected_level = 15
                    exit_level = True
                elif back_btn[0] < mouse_pos[0] < back_btn[0] + back_btn[2] and back_btn[1] < mouse_pos[1] < back_btn[1] + back_btn[3]:
                    welcome()
                    return

        p.display.update()
        clock.tick(fps)

    if selected_level:
        gameloop(selected_level)

def gameloop(init_velocity):
    exit_game = False
    game_over = False
    snake_x = 40
    snake_y = 70
    velocity_x = 0
    velocity_y = 0
    score = 0
    food_x = random.randint(20, screen_width // 1)
    food_y = random.randint(20, screen_height // 1)
    try:
        with open("score.txt", "r") as f:
            content = f.read().strip()
            highscore = int(content) if content else 0
    except FileNotFoundError:
        highscore = 0

    snk_lst = []
    snk_length = 1

    while not exit_game:
        if game_over:
            with open("score.txt", "w") as f:
                f.write(str(highscore))
            window.fill(black)
            text_screen(f"Score : {score}", red, 5, 5)
            text_screen(f"High Score : {highscore}", red, 5, 40)
            text_screen("Game Over!", red, 340, 200)

            mouse_pos = p.mouse.get_pos()
            restart_btn = (300, 270, 200, 50)
            back_btn = (300, 340, 200, 50)
            draw_button(window, restart_btn, "Restart", mouse_pos)
            draw_button(window, back_btn, "Back to Home", mouse_pos)

            for event in p.event.get():
                if event.type == p.QUIT:
                    exit_game = True
                if event.type == p.MOUSEBUTTONDOWN:
                    if restart_btn[0] < mouse_pos[0] < restart_btn[0] + restart_btn[2] and restart_btn[1] < mouse_pos[1] < restart_btn[1] + restart_btn[3]:
                        gameloop(init_velocity)
                        return
                    elif back_btn[0] < mouse_pos[0] < back_btn[0] + back_btn[2] and back_btn[1] < mouse_pos[1] < back_btn[1] + back_btn[3]:
                        welcome()
                        return

            p.display.update()
            clock.tick(fps)
            continue

        for event in p.event.get():
            if event.type == p.QUIT:
                exit_game = True

            if event.type == p.KEYDOWN:
                if event.key == p.K_RIGHT and velocity_x == 0:
                    velocity_x = init_velocity
                    velocity_y = 0
                if event.key == p.K_LEFT and velocity_x == 0:
                    velocity_x = -init_velocity
                    velocity_y = 0
                if event.key == p.K_UP and velocity_y == 0:
                    velocity_y = -init_velocity
                    velocity_x = 0
                if event.key == p.K_DOWN and velocity_y == 0:
                    velocity_y = init_velocity
                    velocity_x = 0

        snake_x += velocity_x
        snake_y += velocity_y

        window.fill(black)

        # Check food collision
        if abs(snake_x - food_x) < 14 and abs(snake_y - food_y) < 14:
            eating_sound.stop()
            eating_sound.play()
            score += 1
            food_x = random.randint(20, screen_width // 2)
            food_y = random.randint(20, screen_height // 2)
            snk_length += 5
            if score > highscore:
                highscore = score

        text_screen(f"Score: {score}", red, 5, 5)

        head = [snake_x, snake_y]
        snk_lst.append(head)

        if len(snk_lst) > snk_length:
            del snk_lst[0]

        # Check boundaries
        if snake_x < 0 or snake_x > screen_width - snake_size or snake_y < 0 or snake_y > screen_height - snake_size:
            game_over = True
            game_over_sound.play()

        # Draw food and snake images
        window.blit(food_img, (food_x, food_y))
        plot_snk(window, snake_img, snk_lst)

        # Check self collision
        if head in snk_lst[:-1]:
            game_over = True
            game_over_sound.play()

        p.display.update()
        clock.tick(fps)

    p.quit()
    quit()

welcome()
