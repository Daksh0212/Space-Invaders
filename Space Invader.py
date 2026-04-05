import pygame
import random
import time
pygame.font.init()
pygame.mixer.init()

pygame.mixer.music.load("contra_base.mp3")
LOSE_SOUND = pygame.mixer.Sound("Mario Lose.mp3")
WIN_SOUND = pygame.mixer.Sound("Mario Win.mp3")


PLAYER_HIT = pygame.USEREVENT+1
SCREEN_HIT = pygame.USEREVENT+2

WIDTH, HEIGTH  = 900, 700
VEL = 10
BULLET_VEL = 7
ENEMY_BULLET_VEL = 5
BLUE_ENEMY_VEL = 2
GREEN_ENEMY_VEL = 3
RED_ENEMY_VEL = 4


WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
FONT_START_SCREEN = pygame.font.SysFont("comicsans", 50)
FONT_LIVES_LEVEL = pygame.font.SysFont("comicsans", 30)
FONT_LOSE_WIN = pygame.font.SysFont("comicsans", 80)



WIN = pygame.display.set_mode((WIDTH, HEIGTH))
pygame.display.set_caption("Space Invaders")

BG = pygame.transform.scale(pygame.image.load("background-black.png"), (WIDTH, HEIGTH))

def start_screen():
    run=True
    while run:
        WIN.blit(BG, (0, 0))
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run = False
                pygame.quit()

            if event.type==pygame.KEYDOWN:
                run=False
        
        draw_start_text=FONT_START_SCREEN.render("Press Any Key To Start The Game", 1, WHITE)
        WIN.blit(draw_start_text, (WIDTH/2-draw_start_text.get_width()/2, HEIGTH/2-draw_start_text.get_height()/2))
        pygame.display.update()

    main()
                
PLAYER_SPACESHIP = pygame.image.load("pixel_ship_yellow.png")
BLUE_SPACESHIP = pygame.image.load("pixel_ship_blue_small.png")
GREEN_SPACESHIP = pygame.image.load("pixel_ship_green_small.png")
RED_SPACESHIP = pygame.image.load("pixel_ship_red_small.png")

def draw(player, player_bullet_list, enemy_list_count_name, enemy_list_count, green_health, red_health, lives, level, enemy_bullet_list):
    WIN.blit(BG, (0,0))

    WIN.blit(PLAYER_SPACESHIP, (player.x, player.y))

    for i in range(len(enemy_list_count_name)):
        if enemy_list_count_name[i]=="BLUE":
            WIN.blit(BLUE_SPACESHIP, (enemy_list_count[i].x, enemy_list_count[i].y))
        if enemy_list_count_name[i]=="GREEN":
            WIN.blit(GREEN_SPACESHIP, (enemy_list_count[i].x, enemy_list_count[i].y))
        if enemy_list_count_name[i]=="RED":
            WIN.blit(RED_SPACESHIP, (enemy_list_count[i].x, enemy_list_count[i].y))
            

    for bullet in player_bullet_list:
        pygame.draw.rect(WIN, YELLOW, bullet)

    pygame.draw.rect(WIN, GREEN, green_health)
    pygame.draw.rect(WIN, RED, red_health)

    lives_text = FONT_LIVES_LEVEL.render("Lives: " + str(lives), 1, WHITE)
    WIN.blit(lives_text, (10, 10))

    level_text = FONT_LIVES_LEVEL.render("Level: " + str(level), 1, WHITE)
    WIN.blit(level_text, (WIDTH-level_text.get_width()-10, 10))

    for bullet in enemy_bullet_list:
        pygame.draw.rect(WIN, BLACK, bullet)
    
    pygame.display.update()
     
 
def player_handle(keys, player, green_health, red_health):
    if keys[pygame.K_LEFT] and player.x-VEL >= 0:
        player.x-=VEL
        green_health.x-=VEL
        red_health.x-=VEL
    if keys[pygame.K_RIGHT] and player.x+VEL+player.width <= WIDTH:
        player.x+=VEL
        green_health.x+=VEL
        red_health.x+=VEL
    if keys[pygame.K_UP] and player.y-VEL >= 500:
        player.y-=VEL
        green_health.y-=VEL
        red_health.y-=VEL
    if keys[pygame.K_DOWN] and player.y+VEL+player.height+30 <= HEIGTH:
        player.y+=VEL
        green_health.y+=VEL
        red_health.y+=VEL




def enemy_movement(enemy_list_count, enemy_list_count_name):
    for i in range(len(enemy_list_count)):
        if enemy_list_count_name[i]=="BLUE":
            enemy_list_count[i].y+=BLUE_ENEMY_VEL
        if enemy_list_count_name[i]=="GREEN":
            enemy_list_count[i].y+=GREEN_ENEMY_VEL
        if enemy_list_count_name[i]=="RED":
            enemy_list_count[i].y+=RED_ENEMY_VEL
            

def handle_bullet(player_bullet_list, enemy_bullet_list):
    for bullet in player_bullet_list:
        bullet.y-=BULLET_VEL

    for bullet in enemy_bullet_list:
        bullet.y+=ENEMY_BULLET_VEL

def handle_collisions(player_bullet_list, enemy_list_count, enemy_list_count_name, player, enemy_bullet_list):
    for enemy in enemy_list_count:
        if player.colliderect(enemy):
            i = enemy_list_count.index(enemy)
            enemy_list_count.remove(enemy)
            enemy_list_count_name.remove(enemy_list_count_name[i])
            pygame.event.post(pygame.event.Event(PLAYER_HIT))
        if enemy.y >= HEIGTH:
            i = enemy_list_count.index(enemy)
            enemy_list_count.remove(enemy)
            enemy_list_count_name.remove(enemy_list_count_name[i])
            pygame.event.post(pygame.event.Event(SCREEN_HIT))
    
    for bullet in player_bullet_list:
        if bullet.y<=0:
            player_bullet_list.remove(bullet)

        for enemy in enemy_list_count:
            if bullet.colliderect(enemy):
                i = enemy_list_count.index(enemy)
                enemy_list_count.remove(enemy)
                enemy_list_count_name.remove(enemy_list_count_name[i])
                player_bullet_list.remove(bullet)

    for bullet in enemy_bullet_list:
        if bullet.y >= HEIGTH:
            enemy_bullet_list.remove(bullet)
        if bullet.colliderect(player):
            pygame.event.post(pygame.event.Event(PLAYER_HIT))
        for player_bullet in player_bullet_list:
            if bullet.colliderect(player_bullet):
                enemy_bullet_list.remove(bullet)
                player_bullet_list.remove(player_bullet)
    

def draw_lose():
    draw_text_lose = FONT_LOSE_WIN.render("You Lost !", 1, WHITE)
    WIN.blit(draw_text_lose, (WIDTH/2-draw_text_lose.get_width()//2, HEIGTH/2-draw_text_lose.get_height()//2))
    pygame.mixer.music.stop()
    LOSE_SOUND.play()
    pygame.display.update()
    pygame.time.delay(5000)
    pygame.quit()

def draw_win():
    draw_text_win = FONT_LOSE_WIN.render("You WIN !", 1, WHITE)
    WIN.blit(draw_text_win, (WIDTH/2-draw_text_win.get_width()//2, HEIGTH/2-draw_text_win.get_height()//2))
    pygame.mixer.music.stop()
    WIN_SOUND.play()
    pygame.display.update()
    pygame.time.delay(6000)
    pygame.quit()


player_health = 10
lives = 10
blue_val = 4
green_val = 2
red_val = 1
level = 1
enemy_add_increment = 1050

green_health = pygame.Rect(WIDTH/2-PLAYER_SPACESHIP.get_width()//2, HEIGTH-100+10, PLAYER_SPACESHIP.get_width(), 15)
red_health = pygame.Rect(WIDTH/2+PLAYER_SPACESHIP.get_width()//2, HEIGTH-100+10, 0, 15)
red_extra_x=0

def main():
    global player_health, lives, blue_val, green_val, red_val, level, enemy_add_increment, green_health, red_health, red_extra_x

    player = pygame.Rect(WIDTH/2-PLAYER_SPACESHIP.get_width()//2, HEIGTH-PLAYER_SPACESHIP.get_height()-100, PLAYER_SPACESHIP.get_width(), PLAYER_SPACESHIP.get_height())
    green_health.x=player.x
    green_health.y=player.y+PLAYER_SPACESHIP.get_height()+10
    red_health.x=player.x+PLAYER_SPACESHIP.get_width()-red_extra_x
    red_health.y=player.y+PLAYER_SPACESHIP.get_height()+10

    pygame.mixer.music.play(-1)
    run = True
    clock=pygame.time.Clock()
    start_time=time.time()
    


    player_bullet_list = []
    enemy_list_name = []
    for j in range(blue_val*level):
        enemy_list_name.append("BLUE")
    for j in range(green_val*level):
        enemy_list_name.append("GREEN")
    for j in range(red_val*level):
        enemy_list_name.append("RED")

    enemy_list_count = []
    enemy_list_count_name = []


    enemy_add_increment = max(500, enemy_add_increment-50)
    enemy_count_time=0
    enemy_bullet_increment=500
    enemy_bullet_time=0
    enemy_bullet_list = []

    while run:
        enemy_count_time+=clock.tick(60)
        elapsed_time=time.time()-start_time

        if enemy_count_time >= enemy_add_increment and len(enemy_list_name) > 0:
            enemy_name = random.choice(enemy_list_name)

            enemy_x = random.randint(50, WIDTH-RED_SPACESHIP.get_width()-50)
            enemy_draw = pygame.Rect(enemy_x, -RED_SPACESHIP.get_height(), RED_SPACESHIP.get_width(), RED_SPACESHIP.get_height())
            enemy_list_count.append(enemy_draw)
            enemy_list_count_name.append(enemy_name)

            enemy_list_name.remove(enemy_name)
            enemy_count_time=0


        # for 


        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run = False
                pygame.quit()

            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE and len(player_bullet_list) < 5:
                    player_bullet = pygame.Rect(player.x+PLAYER_SPACESHIP.get_width()//2, player.y, 10, 30)
                    player_bullet_list.append(player_bullet)

            if event.type==PLAYER_HIT:
                green_health.width-=PLAYER_SPACESHIP.get_width()//player_health  # as its //, check like health <= width//10
                red_health.width+=PLAYER_SPACESHIP.get_width()//player_health
                red_health.x-=PLAYER_SPACESHIP.get_width()//player_health
                red_extra_x+=PLAYER_SPACESHIP.get_width()//player_health

            if event.type==SCREEN_HIT:
                lives-=1

        if lives <= 0 or green_health.width <= 0: #float(PLAYER_SPACESHIP.get_width()/10):
            draw(player, player_bullet_list, enemy_list_count_name, enemy_list_count ,green_health, red_health, lives, level, enemy_bullet_list)
            draw_lose()

        if level==8:
            draw_win()
        
        if len(enemy_list_count) == 0 and elapsed_time >= 1:
            level+=1
            main()

        keys = pygame.key.get_pressed()
        player_handle(keys, player, green_health, red_health)
        enemy_movement(enemy_list_count,enemy_list_count_name)
        handle_bullet(player_bullet_list, enemy_bullet_list)
        handle_collisions(player_bullet_list, enemy_list_count, enemy_list_count_name, player, enemy_bullet_list)
        draw(player, player_bullet_list, enemy_list_count_name, enemy_list_count ,green_health, red_health, lives, level, enemy_bullet_list)

if __name__=="__main__":
    # start_screen()
    main()