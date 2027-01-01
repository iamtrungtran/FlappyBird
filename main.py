import os
import pygame
import sys
import random


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller."""
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


pygame.init()

#Screen
screen = pygame.display.set_mode((576, 1024))
clock = pygame.time.Clock()
font = pygame.font.SysFont('04b_19', 30)
icon = pygame.image.load(resource_path('sprites/icon.png'))
background = pygame.image.load(resource_path('sprites/background-night.png'))
background = pygame.transform.scale2x(background)
pygame.display.set_caption("Plappy Bird - VS020809")
pygame.display.set_icon(icon)
game_active = True  #Biến để kiểm soát trạng thái game
#Floor
floor = pygame.image.load(resource_path('sprites/base.png'))
floor = pygame.transform.scale2x(floor)
floor_x = 0
#Bird
bird = pygame.image.load(resource_path('sprites/bluebird-midflap.png'))
bird = pygame.transform.scale2x(bird)
bird_rect = bird.get_rect(center = (150, 512))
gravity = 0.1
bird_movement = 0
#Pipe
pipe = pygame.image.load(resource_path('sprites/pipe-red.png'))
pipe = pygame.transform.scale2x(pipe)
pipe_y = random.randint(1024, 1300)
pipe_x = 628
pipetop = pygame.image.load(resource_path('sprites/pipe-red.png'))
pipetop = pygame.transform.scale2x(pipetop)
pipe_top = pygame.transform.flip(pipetop, False, True)
gap = 1150 #Khoảng cách chim bay qua
pipetop_y = pipe_y - gap - 320
pipetop_x = 628
speed = 2
#Các thành phần trong game
score = 0
sound_score = pygame.mixer.Sound(resource_path('audio/point.wav'))
game_Over = pygame.image.load(resource_path('sprites/gameover.png'))
game_Over = pygame.transform.scale2x(game_Over)
gameOver_rect = game_Over.get_rect(center=(576/2,1024/2))
hit_sound = pygame.mixer.Sound(resource_path('audio/hit.wav'))
wing_sound = pygame.mixer.Sound(resource_path('audio/wing.wav'))
die_sound = pygame.mixer.Sound(resource_path('audio/die.wav'))
hearts = 3

while True:
    screen.blit(background, (0, 0))
    # Score
    score_render = font.render("Score: " + str(score), True, (255, 255, 255))
    hearts_render = font.render("Hearts: " + str(hearts), True, (255, 99, 71))
    if game_active: #Game_play screen
        # Pipe movement
        pipe_rect = pipe.get_rect(bottomright=(pipe_x, pipe_y))
        pipetop_rect = pipe.get_rect(topright=(pipetop_x, pipetop_y))
        screen.blit(pipe, pipe_rect)
        screen.blit(pipe_top, pipetop_rect)
        pipe_x -= speed
        pipetop_x -= speed
        if pipe_x < 0:
            pipe_x = 628
            pipe_y = random.randint(1024, 1300)
        if pipetop_x < 0:
            pipetop_x = 628
            pipetop_y = pipe_y - gap - 320
        if pipe_x == 140:
            score += 1
            sound_score.play()
        #Bird movement
        screen.blit(bird, bird_rect)
        bird_movement += gravity
        bird_rect.centery += bird_movement
        #Floor movement
        floor_x -= 1
        screen.blit(floor, (floor_x, 812))
        screen.blit(floor, (floor_x + 576, 812))
        if floor_x <= -576:
            floor_x = 0
        #Score
        screen.blit(score_render, (10, 10))
        screen.blit(hearts_render, (10, 45))
    else: #Game_Over screen
        screen.blit(game_Over, gameOver_rect)
        screen.blit(floor, (floor_x, 812))
        screen.blit(floor, (floor_x + 576, 812))
        playagain_render = font.render("Press ENTER to play agian", True, (255, 255, 255))
        playagain_rect = playagain_render.get_rect(center=(576/2,1024/2 + 80))
        screen.blit(playagain_render, playagain_rect)
        score_rect = score_render.get_rect(center=(576 / 2, 1024 / 2 + 120))
        screen.blit(score_render, score_rect)
    #Kiểm tra va chạm giữa chim và cột, sàn
    collision = bird_rect.colliderect(pipe_rect) or bird_rect.colliderect(pipetop_rect) or bird_rect.centery <= - 10 or bird_rect.centery >= 800
    if collision and game_active:
        hearts -= 1
        if hearts > 0:
            bird_rect.center = (150,512)
            bird_movement = 0
            pipe_x = 750
            pipe_y = random.randint(1024, 1300)
            pipetop_x = 750
            pipetop_y = pipe_y - gap - 320
            hit_sound.play()
        else:
            game_active = False
            die_sound.play()
            hit_sound.play()
    #Kiểm tra sự kiện game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and game_active == True:
                bird_movement = -4
                wing_sound.play()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active == True:
                bird_movement = -4
                wing_sound.play()
            if event.key == pygame.K_RETURN and game_active == False:
                game_active = True
                score = 0
                hearts = 3
                pipe_x = 628
                pipetop_x = 628
                bird_rect.center = (150, 512)
                bird_movement = 0
    pygame.display.update()
    clock.tick(120)