import pygame
import random
import math
import sys
import os

pygame.init()

# =========================================================
# CONFIG
# =========================================================

WIDTH = 1200
HEIGHT = 680
CELL = 40

GRID_W = WIDTH // CELL
GRID_H = HEIGHT // CELL

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Legends AAA")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 18)
big_font = pygame.font.SysFont("Arial", 80)

# =========================================================
# COLORS
# =========================================================

WHITE = (255,255,255)
BLACK = (0,0,0)

RED = (255,70,70)
GREEN = (70,220,120)
BLUE = (80,140,255)
PURPLE = (180,80,255)
YELLOW = (255,220,80)

# =========================================================
# BIOMES
# =========================================================

BIOMES = [

    {
        "name":"Désert",
        "color":(220,190,120),
        "boss_goal":150
    },

    {
        "name":"Océan",
        "color":(60,120,220),
        "boss_goal":250
    },

    {
        "name":"Jungle",
        "color":(70,170,90),
        "boss_goal":350
    },

    {
        "name":"Lune",
        "color":(90,90,110),
        "boss_goal":450
    }

]

# =========================================================
# SAVE SYSTEM
# =========================================================

def load_best():

    if os.path.exists("best_score.txt"):

        with open("best_score.txt","r") as f:
            return int(f.read())

    return 0

def save_best(score):

    if score > load_best():

        with open("best_score.txt","w") as f:
            f.write(str(score))

# =========================================================
# PARTICLES
# =========================================================

particles = []

def spawn_particles(pos,color,count):

    for _ in range(count):

        particles.append({

            "x":pos[0],
            "y":pos[1],

            "vx":random.uniform(-5,5),
            "vy":random.uniform(-5,5),

            "life":random.randint(20,50),

            "color":color

        })

def update_particles():

    for p in particles[:]:

        p["x"] += p["vx"]
        p["y"] += p["vy"]

        p["life"] -= 1

        if p["life"] <= 0:
            particles.remove(p)

def draw_particles():

    for p in particles:

        pygame.draw.circle(

            screen,
            p["color"],

            (
                int(p["x"]),
                int(p["y"])
            ),

            5
        )

# =========================================================
# RANDOM POSITION
# =========================================================

def random_position(blocked):

    while True:

        x = random.randint(0, GRID_W - 1) * CELL
        y = random.randint(0, GRID_H - 1) * CELL

        pos = (x,y)

        if pos not in blocked:
            return pos

# =========================================================
# MENU
# =========================================================

def menu():

    name = ""

    colors = [

        GREEN,
        BLUE,
        PURPLE

    ]

    selected = 0

    while True:

        screen.fill((20,20,30))

        title = big_font.render(
            "SNAKE LEGENDS",
            True,
            WHITE
        )

        screen.blit(
            title,
            (
                WIDTH//2 - title.get_width()//2,
                100
            )
        )

        txt = font.render(
            "Entrez votre pseudo :",
            True,
            WHITE
        )

        screen.blit(txt,(120,260))

        pseudo = font.render(
            name,
            True,
            YELLOW
        )

        screen.blit(pseudo,(120,320))

        pygame.draw.circle(
            screen,
            colors[selected],
            (180,450),
            35
        )

        info = small_font.render(
            "← → pour changer couleur",
            True,
            WHITE
        )

        screen.blit(info,(240,442))

        play = font.render(
            "ENTER pour jouer",
            True,
            WHITE
        )

        screen.blit(play,(120,560))

        pygame.display.update()

        for e in pygame.event.get():

            if e.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:

                if e.key == pygame.K_RETURN and name:
                    return name, colors[selected]

                elif e.key == pygame.K_BACKSPACE:
                    name = name[:-1]

                elif e.key == pygame.K_LEFT:
                    selected = (selected - 1) % len(colors)

                elif e.key == pygame.K_RIGHT:
                    selected = (selected + 1) % len(colors)

                else:

                    if len(name) < 12:
                        name += e.unicode

# =========================================================
# TRANSITION
# =========================================================

def biome_transition(name,color):

    for i in range(50):

        clock.tick(60)

        overlay = pygame.Surface((WIDTH,HEIGHT))

        overlay.fill(color)

        overlay.set_alpha(i * 5)

        screen.blit(overlay,(0,0))

        txt = big_font.render(
            name,
            True,
            WHITE
        )

        screen.blit(
            txt,
            (
                WIDTH//2 - txt.get_width()//2,
                HEIGHT//2 - txt.get_height()//2
            )
        )

        pygame.display.update()

# =========================================================
# DEATH ANIMATION
# =========================================================

def death_animation(snake,color):

    particles.clear()

    for s in snake:

        spawn_particles(
            (
                s[0] + CELL//2,
                s[1] + CELL//2
            ),
            RED,
            25
        )

    for i in range(90):

        clock.tick(60)

        screen.fill(color)

        update_particles()
        draw_particles()

        if i < 20:

            flash = pygame.Surface((WIDTH,HEIGHT))

            flash.fill((255,0,0))

            flash.set_alpha(180 - i * 8)

            screen.blit(flash,(0,0))

        if i > 15:

            size = int(min(100,(i-15)*5))

            dyn = pygame.font.SysFont("Arial",size)

            txt = dyn.render(
                "GAME OVER",
                True,
                WHITE
            )

            screen.blit(
                txt,
                (
                    WIDTH//2 - txt.get_width()//2,
                    HEIGHT//2 - 70
                )
            )

        pygame.display.update()

# =========================================================
# GAME OVER SCREEN
# =========================================================

def game_over_screen(player,score):

    save_best(score)

    best = load_best()

    while True:

        clock.tick(60)

        screen.fill((10,10,10))

        title = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            title,
            (
                WIDTH//2 - title.get_width()//2,
                90
            )
        )

        lines = [

            f"Joueur : {player}",
            f"Score : {score}",
            f"Meilleur Score : {best}"

        ]

        y = 280

        for line in lines:

            txt = font.render(
                line,
                True,
                WHITE
            )

            screen.blit(
                txt,
                (
                    WIDTH//2 - txt.get_width()//2,
                    y
                )
            )

            y += 60

        replay = font.render(
            "R = Rejouer | Q = Quitter",
            True,
            WHITE
        )

        screen.blit(
            replay,
            (
                WIDTH//2 - replay.get_width()//2,
                560
            )
        )

        pygame.display.update()

        for e in pygame.event.get():

            if e.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:

                if e.key == pygame.K_r:
                    return True

                if e.key == pygame.K_q:

                    pygame.quit()
                    sys.exit()

# =========================================================
# CREATE GHOST
# =========================================================

def create_ghost(snake):

    pos = random_position(snake)

    return {

        "x":pos[0],
        "y":pos[1],

        "timer":0

    }

# =========================================================
# CREATE BOSS
# =========================================================

def create_boss(snake,biome):

    pos = random_position(snake)

    return {

        "x":pos[0],
        "y":pos[1],

        "hp":5 + biome * 2,
        "max_hp":5 + biome * 2,

        "timer":0

    }

# =========================================================
# GAME
# =========================================================

def game(player,color):

    while True:

        snake = [(200,200)]

        direction = (CELL,0)

        food = random_position(snake)

        score = 0

        biome = 0

        biome_score = 0

        speed = 4

        portal = None

        portal_open = False

        ghosts = [create_ghost(snake)]

        boss = None

        boss_alive = False

        boss_defeated = False

        while True:

            clock.tick(speed)

            # =====================================================
            # EVENTS
            # =====================================================

            for e in pygame.event.get():

                if e.type == pygame.QUIT:

                    pygame.quit()
                    sys.exit()

                if e.type == pygame.KEYDOWN:

                    if e.key == pygame.K_UP and direction != (0,CELL):
                        direction = (0,-CELL)

                    if e.key == pygame.K_DOWN and direction != (0,-CELL):
                        direction = (0,CELL)

                    if e.key == pygame.K_LEFT and direction != (CELL,0):
                        direction = (-CELL,0)

                    if e.key == pygame.K_RIGHT and direction != (-CELL,0):
                        direction = (CELL,0)

            # =====================================================
            # MOVE
            # =====================================================

            x = (snake[0][0] + direction[0]) % WIDTH
            y = (snake[0][1] + direction[1]) % HEIGHT

            head = (x,y)

            snake.insert(0,head)

            # =====================================================
            # DEATH
            # =====================================================

            if head in snake[1:]:

                death_animation(
                    snake,
                    BIOMES[biome]["color"]
                )

                replay = game_over_screen(
                    player,
                    score
                )

                if replay:
                    break
                else:
                    return

            # =====================================================
            # FOOD
            # =====================================================

            if head == food:

                score += 10
                biome_score += 10

                spawn_particles(

                    (
                        food[0] + CELL//2,
                        food[1] + CELL//2
                    ),

                    RED,
                    15
                )

                food = random_position(snake)

            else:

                snake.pop()

            # =====================================================
            # GHOSTS
            # =====================================================

            ghost_speed = max(3, 9 - biome)

            for ghost in ghosts:

                ghost["timer"] += 1

                if ghost["timer"] >= ghost_speed:

                    ghost["timer"] = 0

                    gx = ghost["x"]
                    gy = ghost["y"]

                    directions = [

                        (CELL,0),
                        (-CELL,0),
                        (0,CELL),
                        (0,-CELL)

                    ]

                    best_dir = None
                    best_distance = -999999

                    for d in directions:

                        nx = gx + d[0]
                        ny = gy + d[1]

                        if nx < 0 or nx >= WIDTH:
                            continue

                        if ny < 0 or ny >= HEIGHT:
                            continue

                        distance = abs(nx - head[0]) + abs(ny - head[1])

                        if distance > best_distance:

                            best_distance = distance
                            best_dir = d

                    if best_dir:

                        ghost["x"] += best_dir[0]
                        ghost["y"] += best_dir[1]

            # collision fantômes
            for ghost in ghosts[:]:

                if head == (ghost["x"], ghost["y"]):

                    score += 25
                    biome_score += 25

                    spawn_particles(

                        (
                            ghost["x"] + CELL//2,
                            ghost["y"] + CELL//2
                        ),

                        PURPLE,
                        30
                    )

                    ghosts.remove(ghost)

                    ghosts.append(create_ghost(snake))

            # =====================================================
            # BOSS SPAWN
            # =====================================================

            goal = BIOMES[biome]["boss_goal"]

            if (

                not boss_alive
                and not boss_defeated
                and biome_score >= goal

            ):

                boss = create_boss(snake, biome)

                boss_alive = True

            # =====================================================
            # BOSS UPDATE
            # =====================================================

            if boss_alive and boss:

                boss_speed = max(2, 8 - biome)

                boss["timer"] += 1

                if boss["timer"] >= boss_speed:

                    boss["timer"] = 0

                    bx = boss["x"]
                    by = boss["y"]

                    directions = [

                        (CELL,0),
                        (-CELL,0),
                        (0,CELL),
                        (0,-CELL)

                    ]

                    best_dir = None
                    best_distance = 999999

                    for d in directions:

                        nx = bx + d[0]
                        ny = by + d[1]

                        if nx < 0 or nx >= WIDTH:
                            continue

                        if ny < 0 or ny >= HEIGHT:
                            continue

                        distance = abs(nx - head[0]) + abs(ny - head[1])

                        if distance < best_distance:

                            best_distance = distance
                            best_dir = d

                    if best_dir:

                        boss["x"] += best_dir[0]
                        boss["y"] += best_dir[1]

            # =====================================================
            # BOSS HIT
            # =====================================================

            if boss_alive and boss:

                if head == (boss["x"], boss["y"]):

                    boss["hp"] -= 1

                    spawn_particles(

                        (
                            boss["x"] + CELL//2,
                            boss["y"] + CELL//2
                        ),

                        RED,
                        40
                    )

                    if len(snake) > 1:
                        snake.pop()

                    if boss["hp"] <= 0:

                        score += 200
                        biome_score += 200

                        spawn_particles(

                            (
                                boss["x"] + CELL//2,
                                boss["y"] + CELL//2
                            ),

                            YELLOW,
                            120
                        )

                        boss_alive = False
                        boss_defeated = True

                        portal_open = True

                        portal = random_position(snake)

            # =====================================================
            # PORTAL
            # =====================================================

            if portal_open and portal:

                if head == portal:

                    biome += 1

                    if biome >= len(BIOMES):
                        biome = 0

                    biome_transition(

                        BIOMES[biome]["name"],
                        BIOMES[biome]["color"]

                    )

                    # reset biome progression
                    biome_score = 0

                    portal = None

                    portal_open = False

                    boss_alive = False
                    boss_defeated = False

                    boss = None

                    speed += 1

                    # fantômes plus nombreux
                    ghosts.append(create_ghost(snake))

            # =====================================================
            # DRAW
            # =====================================================

            screen.fill(BIOMES[biome]["color"])

            # snake
            for i,s in enumerate(snake):

                ratio = 1 - i/max(1,len(snake))

                col = (

                    max(0,int(color[0] * ratio)),
                    max(0,int(color[1] * ratio)),
                    max(0,int(color[2] * ratio))

                )

                pygame.draw.rect(

                    screen,
                    col,

                    (
                        s[0],
                        s[1],
                        CELL,
                        CELL
                    ),

                    border_radius=10
                )

            # yeux
            pygame.draw.circle(

                screen,
                WHITE,

                (
                    snake[0][0] + 10,
                    snake[0][1] + 12
                ),

                4
            )

            pygame.draw.circle(

                screen,
                WHITE,

                (
                    snake[0][0] + 30,
                    snake[0][1] + 12
                ),

                4
            )

            # pomme
            pygame.draw.circle(

                screen,
                RED,

                (
                    food[0] + CELL//2,
                    food[1] + CELL//2
                ),

                16
            )

            pygame.draw.rect(

                screen,
                GREEN,

                (
                    food[0] + 18,
                    food[1] + 4,
                    4,
                    10
                )
            )

            # fantômes
            for ghost in ghosts:

                gx = ghost["x"]
                gy = ghost["y"]

                pygame.draw.circle(

                    screen,
                    PURPLE,

                    (
                        gx + CELL//2,
                        gy + CELL//2 - 4
                    ),

                    16
                )

                pygame.draw.rect(

                    screen,
                    PURPLE,

                    (
                        gx + 4,
                        gy + 18,
                        32,
                        14
                    )
                )

                pygame.draw.circle(
                    screen,
                    WHITE,
                    (gx + 14, gy + 14),
                    5
                )

                pygame.draw.circle(
                    screen,
                    WHITE,
                    (gx + 26, gy + 14),
                    5
                )

            # boss
            if boss_alive and boss:

                bx = boss["x"]
                by = boss["y"]

                pygame.draw.rect(

                    screen,
                    (200,40,40),

                    (
                        bx,
                        by,
                        CELL,
                        CELL
                    ),

                    border_radius=8
                )

                pygame.draw.circle(
                    screen,
                    WHITE,
                    (bx + 10, by + 12),
                    5
                )

                pygame.draw.circle(
                    screen,
                    WHITE,
                    (bx + 30, by + 12),
                    5
                )

                # barre pv
                pygame.draw.rect(

                    screen,
                    RED,

                    (
                        bx - 5,
                        by - 20,
                        CELL + 10,
                        10
                    )
                )

                hp_width = int(

                    ((CELL + 10) * boss["hp"])
                    / boss["max_hp"]

                )

                pygame.draw.rect(

                    screen,
                    GREEN,

                    (
                        bx - 5,
                        by - 20,
                        hp_width,
                        10
                    )
                )

                pv = small_font.render(

                    f"{boss['hp']} PV",

                    True,
                    WHITE
                )

                screen.blit(
                    pv,
                    (
                        bx,
                        by - 42
                    )
                )

            # portail
            if portal_open and portal:

                pulse = abs(
                    math.sin(
                        pygame.time.get_ticks()/250
                    )
                )

                radius = int(18 + pulse * 10)

                pygame.draw.circle(

                    screen,
                    PURPLE,

                    (
                        portal[0] + CELL//2,
                        portal[1] + CELL//2
                    ),

                    radius,
                    5
                )

            # particles
            update_particles()
            draw_particles()

            # HUD
            hud = font.render(

                f"{player} | Score : {score} | Biome : {BIOMES[biome]['name']} | Niveau : {biome+1}",

                True,
                WHITE
            )

            screen.blit(hud,(10,10))

            biome_txt = small_font.render(

                f"Progression biome : {biome_score} / {BIOMES[biome]['boss_goal']}",

                True,
                WHITE
            )

            screen.blit(biome_txt,(10,42))

            if boss_alive:

                boss_txt = small_font.render(

                    f"BOSS PV : {boss['hp']} / {boss['max_hp']}",

                    True,
                    RED
                )

                screen.blit(boss_txt,(10,70))

            elif boss_defeated:

                portal_txt = small_font.render(

                    "Boss vaincu ! Trouvez le portail !",

                    True,
                    YELLOW
                )

                screen.blit(portal_txt,(10,70))

            pygame.display.update()

# =========================================================
# MAIN LOOP
# =========================================================

while True:

    player,color = menu()

    game(player,color)