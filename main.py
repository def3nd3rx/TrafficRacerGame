import random
import pygame
import pygame.freetype
from my_car import MyCar
from road import Road
from traffic import TrafficCar

pygame.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 900
ROAD_CENTER = SCREEN_WIDTH // 2

LANE_LEFT_1 = 80
LANE_LEFT_2 = 220
LANE_RIGHT_1 = 380
LANE_RIGHT_2 = 520

LEFT_LANES = [LANE_LEFT_1, LANE_LEFT_2]
RIGHT_LANES = [LANE_RIGHT_1, LANE_RIGHT_2]

clock = pygame.time.Clock()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Traffic Racer')
background_color = (0, 0, 0)

my_car_sound = pygame.mixer.Sound('sounds/engine.wav')
crash_sound = pygame.mixer.Sound('sounds/crash.wav')
engine_playing = False

font = pygame.freetype.Font(None, 28)
font_big = pygame.freetype.Font(None, 44)
font_small = pygame.freetype.Font(None, 20)

road_group = pygame.sprite.Group()
traffic_cars_group = pygame.sprite.Group()

spawn_road_time = pygame.USEREVENT
pygame.time.set_timer(spawn_road_time, 1000)

spawn_traffic_time = pygame.USEREVENT + 1
pygame.time.set_timer(spawn_traffic_time, 800)

def get_car_image(filename, size, angle=0):
    image = pygame.image.load(filename).convert_alpha()
    image = pygame.transform.scale(image, size)
    if angle != 0:
        image = pygame.transform.rotate(image, angle)
    return image

road_image = pygame.image.load('images/road.png')
road_image = pygame.transform.scale(road_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

player_car_data = [
    {
        'name': 'Mercedes',
        'image': get_car_image('images/mercedes.png', (110, 75), -90),
        'preview': get_car_image('images/mercedes.png', (130, 85), 0),
    },
    {
        'name': 'Ferrari',
        'image': get_car_image('images/ferrafi.png', (110, 75), -90),
        'preview': get_car_image('images/ferrafi.png', (130, 85), 0),
    },
    {
        'name': 'Formula 1',
        'image': get_car_image('images/formula1.png', (110, 75), -90),
        'preview': get_car_image('images/formula1.png', (130, 85), 0),
    },
    {
        'name': 'Lamborghini',
        'image': get_car_image('images/lamborgini.png', (110, 75), -90),
        'preview': get_car_image('images/lamborgini.png', (130, 85), 0),
    },
    {
        'name': 'Police',
        'image': get_car_image('images/police_car.png', (110, 75), -90),
        'preview': get_car_image('images/police_car.png', (130, 85), 0),
    },
    {
        'name': 'Corvette',
        'image': get_car_image('images/corvette.png', (110, 75), -90),
        'preview': get_car_image('images/corvette.png', (130, 85), 0),
    },
]

traffic_right_images = [
    get_car_image('images/traffic_car2.png', (100, 65), -90),
    get_car_image('images/traffic_car3.png', (100, 65), -90),
    get_car_image('images/traffic_car5.png', (100, 65), -90), 
]

traffic_left_images = [
    get_car_image('images/traffic_car1.png', (100, 65), 90),
    get_car_image('images/traffic_car4.png', (100, 65), 90),
]


def spawn_initial_roads():
    road_group.empty()
    road_group.add(Road(road_image, (ROAD_CENTER, SCREEN_HEIGHT // 2)))
    road_group.add(Road(road_image, (ROAD_CENTER, -SCREEN_HEIGHT // 2 + 50)))


def spawn_road():
    road_group.add(Road(road_image, (ROAD_CENTER, -SCREEN_HEIGHT + 100)))


def spawn_traffic():
    if random.random() < 0.5:
        lane_x = random.choice(RIGHT_LANES)
        y = random.randint(SCREEN_HEIGHT + 30, SCREEN_HEIGHT + 100)
        speed = random.randint(2, 5)
        img = random.choice(traffic_right_images)
        traffic_cars_group.add(TrafficCar(img, (lane_x, y), speed, direction="up"))
    else:
        lane_x = random.choice(LEFT_LANES)
        y = random.randint(-100, -30)
        speed = random.randint(4, 9)
        img = random.choice(traffic_left_images)
        traffic_cars_group.add(TrafficCar(img, (lane_x, y), speed, direction="down"))

def draw_all(my_car):
    road_group.update()
    road_group.draw(screen)
    traffic_cars_group.update(traffic_cars_group)
    traffic_cars_group.draw(screen)
    my_car.draw(screen)


def draw_hp_bar(hp, max_hp=3):
    for i in range(max_hp):
        x = 10 + i * 35
        y = 100
        if i < hp:
            pygame.draw.rect(screen, (255, 60, 60), (x, y, 28, 22), border_radius=5)
        else:
            pygame.draw.rect(screen, (80, 80, 80), (x, y, 28, 22), border_radius=5)
    font_small.render_to(screen, (120, 95), f"HP: {hp}/{max_hp}", (255, 200, 200))


def render_centered(font_obj, surface, y, text, color):
    rect = font_obj.get_rect(text)
    x = (SCREEN_WIDTH - rect.width) // 2
    font_obj.render_to(surface, (x, y), text, color)

def draw_car_selection(selected_index):
    render_centered(font_big, screen, 40, "CHOOSE YOUR CAR", (255, 255, 255))

    cols = 3
    box_w = 170
    box_h = 200
    gap_x = 15
    gap_y = 20
    total_w = cols * box_w + (cols - 1) * gap_x
    start_x = (SCREEN_WIDTH - total_w) // 2
    start_y = 100

    for i, car_data in enumerate(player_car_data):
        col = i % cols
        row = i // cols
        box_x = start_x + col * (box_w + gap_x)
        box_y = start_y + row * (box_h + gap_y)

        border_color = (255, 200, 0) if i == selected_index else (100, 100, 100)
        border_width = 4 if i == selected_index else 2
        pygame.draw.rect(screen, border_color, (box_x, box_y, box_w, box_h), border_width, border_radius=12)

        name_rect = font_small.get_rect(car_data['name'])
        name_x = box_x + (box_w - name_rect.width) // 2
        font_small.render_to(screen, (name_x, box_y + 12), car_data['name'], (255, 255, 255))

        preview = pygame.transform.scale(car_data['preview'], (120, 80))
        preview_rect = preview.get_rect(center=(box_x + box_w // 2, box_y + 120))
        screen.blit(preview, preview_rect)

    render_centered(font_small, screen, 570, "A/D or LEFT/RIGHT to select", (180, 180, 180))
    render_centered(font_small, screen, 600, "ENTER to confirm  |  ESC - back", (130, 130, 130))

game_state = "menu"
score = 0
selected_car_index = 0
my_car = None

spawn_initial_roads()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if game_state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = "select_car"
                elif event.key == pygame.K_q:
                    running = False

        elif game_state == "select_car":
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    selected_car_index = (selected_car_index - 1) % len(player_car_data)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    selected_car_index = (selected_car_index + 1) % len(player_car_data)
                elif event.key in (pygame.K_UP, pygame.K_w):
                    selected_car_index = (selected_car_index - 3) % len(player_car_data)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    selected_car_index = (selected_car_index + 3) % len(player_car_data)
                elif event.key == pygame.K_RETURN:
                    car_img = player_car_data[selected_car_index]['image']
                    my_car = MyCar((LANE_RIGHT_1, 700), car_img)
                    traffic_cars_group.empty()
                    spawn_initial_roads()
                    score = 0
                    game_state = "game"
                    if not engine_playing:
                        my_car_sound.play(-1)
                        engine_playing = True
                elif event.key == pygame.K_ESCAPE:
                    game_state = "menu"

        elif game_state == "game":
            if event.type == spawn_road_time:
                spawn_road()
            if event.type == spawn_traffic_time:
                spawn_traffic()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                game_state = "menu"
                if engine_playing:
                    my_car_sound.stop()
                    engine_playing = False

        elif game_state == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    car_img = player_car_data[selected_car_index]['image']
                    my_car = MyCar((LANE_RIGHT_1, 700), car_img)
                    traffic_cars_group.empty()
                    spawn_initial_roads()
                    score = 0
                    game_state = "game"
                    if not engine_playing:
                        my_car_sound.play(-1)
                        engine_playing = True
                elif event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                    if engine_playing:
                        my_car_sound.stop()
                        engine_playing = False

    screen.fill(background_color)

    if game_state == "menu":
        road_group.update()
        road_group.draw(screen)

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        render_centered(font_big, screen, 320, "TRAFFIC RACER", (255, 255, 255))
        render_centered(font, screen, 400, "Press ENTER to start", (200, 200, 200))
        render_centered(font_small, screen, 450, "Press Q to quit", (130, 130, 130))

    elif game_state == "select_car":
        draw_car_selection(selected_car_index)

    elif game_state == "game":
        my_car.move()
        draw_all(my_car)

        score += 1
        font.render_to(screen, (10, 65), f"Score: {score}", (255, 255, 255))
        draw_hp_bar(my_car.hp)

        my_car.crash(crash_sound, traffic_cars_group)

        if my_car.game_status == "game_over":
            game_state = "game_over"
            if engine_playing:
                my_car_sound.stop()
                engine_playing = False

    elif game_state == "game_over":
        if my_car:
            draw_all(my_car)

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        render_centered(font_big, screen, 300, "GAME OVER", (255, 80, 80))
        render_centered(font, screen, 380, f"Score: {score}", (255, 255, 255))
        render_centered(font, screen, 440, "Press R to restart", (200, 200, 200))
        render_centered(font, screen, 480, "Press ESC for menu", (160, 160, 160))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
