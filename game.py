#speed game
#v0.4_A
#by python-nerd1235
F_V=0.2
import pygame
import json
import sys
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
try:
    with open("level.json", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("failed to find level.json")
    sys.exit()
try:
    blocks=data["B"]
    end=[450,0]
    #boom boom earth die if bad format
    if data["F"]!=f"FORMAT {F_V}":3/0
    
except:
    print("Bad format in level.json")
    sys.exit()
pygame.init()
def load_bmp(textures):
    loded={}
    for i in textures:
        print(i)
        try:loded[i.replace(".bmp", "")]=pygame.image.load(i).convert()
        except FileNotFoundError:raise TypeError("LOL LOL HEHEHEHEHEHEHE")
    return loded
text_font = pygame.font.SysFont('Arial', 15)
menu_font = pygame.font.SysFont('Arial', 30)
TEXTURES = ["textures\player.bmp","textures\\flag.bmp", "textures\spike.bmp"]
win = pygame.display.set_mode((500, 500))
try:loded = load_bmp(TEXTURES)
except TypeError:
    print("Texture not found.")
    sys.exit()
running = True
x=0
wIn=None
y=400
time=0
menu=0
win = pygame.display.set_mode((500, 500))
win.fill((255, 0, 0))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if menu == 2:
        win.fill((0, 255, 0))
        #UI
        pygame.draw.rect(win, (255, 255, 255), (0, 450, 500, 50))
        #Player
        win.blit(loded["textures\player"], (x, y))
        #Flag
        win.blit(loded["textures\\flag"], (end[0], end[1]))
        #More UI
        text=text_font.render(f'time: {time}', True, (0, 0, 255))
        #blocks
        for i in blocks:
            win.blit(loded["textures\\spike"], (i[0], i[1]))
        win.blit(text, (30, 470))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and y>0:
            y-=50
        if keys[pygame.K_DOWN] and y<400:
            y+=50
        if keys[pygame.K_LEFT] and x>0:
            x-=50
        if keys[pygame.K_RIGHT] and x<450:
            x+=50
        if [x, y] in blocks:
            wIn=False
            menu = 0
        if [x, y]==end:
            wIn=True
            menu = 0
        pygame.display.update()
        time+=1
        pygame.time.Clock().tick(30)
    elif menu == 0:
        if wIn == True:
            win.fill((0, 0, 0))
            text=text_font.render(f"YOU WIN! TIME: {time}", True, (255, 255, 255))
            win.blit(text, (200, 200))
            pygame.display.update()
            pygame.time.wait(1500)
            wIn = None
        elif wIn == False:
            win.fill((255, 0, 0))
            text=text_font.render(f"YOU DIED.", True, (255, 255, 255))
            win.blit(text, (200, 200))
            pygame.display.update()
            pygame.time.wait(1000)
            wIn = None
        win.fill((0, 0, 0))
        text=menu_font.render(f'Press space to play!', True, (255, 255, 255))
        win.blit(text, (200, 200))
        pygame.display.update()
        x=0
        y=400
        time=0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            menu=1
    elif menu == 1:
        win.fill((255, 0, 0))
        text=text_font.render(f"GET REDY!", True, (255, 255, 255))
        win.blit(text, (200, 200))
        pygame.display.update()
        pygame.time.wait(1000)
        win.fill((255, 0, 0))
        text=text_font.render(f"GO!", True, (255, 255, 255))
        win.blit(text, (200, 200))
        pygame.display.update()
        pygame.time.wait(100)
        x=0
        y=400
        menu = 2
pygame.quit()
