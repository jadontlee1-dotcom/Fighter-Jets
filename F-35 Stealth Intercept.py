import pygame
from sys import exit
from random import randint, choice
import random
import time
score = 0

class Player(pygame.sprite.Sprite):
#This class is defines the player jet.
    def __init__(self):
        super().__init__()
        F35_model = pygame.image.load("graphics/Jets/F-35V3.png").convert_alpha()
        F35_model = pygame.transform.rotozoom(F35_model,0,0.08)
        self.player_index = 0
        self.player_rotated= pygame.transform.rotate(F35_model, 14)
        self.player_rotated2= pygame.transform.rotate(F35_model, -14)

        missile = pygame.image.load("graphics/Snake/Snake_1.png").convert_alpha()

        self.missile = missile
        
        self.last_fired = 0


        self.image = F35_model
        self.rect = self.image.get_rect(midbottom = (80,300))
        self.hitbox = self.rect.inflate(-16, -10)

        #self.SOUNDSPOT = pygame.mixer.Sound("audio/jump.mp3")
        #self.SOUNDSPOT.set_volume(0.5)

    #Takes the input of the player jet
    def player_input(self):
        basic_pos = pygame.image.load("graphics/Jets/F-35V3.png").convert_alpha()
        basic_pos = pygame.transform.rotozoom(basic_pos,0,0.08)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.rect.bottom -=5
            self.image = self.player_rotated

            #self.jump_sound.play()
        elif keys[pygame.K_s]:
            self.rect.bottom +=5
            self.image = self.player_rotated2
            #self.jump_sound.play()

        elif keys[pygame.K_d]:
            self.rect.x +=5
            self.image = basic_pos

        elif keys[pygame.K_a]:
            self.rect.x -=5     
            self.image = basic_pos 

        else:
            self.image = basic_pos 

    def update(self):
        self.hitbox.center = self.rect.center
        self.player_input()

class Missiles(pygame.sprite.Sprite):
    def __init__(self, rect):
        super().__init__()
        self.missile = pygame.image.load("graphics/missile.png")
        self.missile = pygame.transform.rotozoom(self. missile,0,0.4)

        self.image = self.missile
        
        player_x = rect.x + 65
        player_y = rect.bottom

        self.rect = self.image.get_rect(midbottom = (player_x, player_y))
        self.hitbox = self.rect.inflate(-10, -5)

        self.jump_sound = pygame.mixer.Sound("audio/jump.mp3")
        self.jump_sound.set_volume(0.5)






    

    
    def update(self):
        self.rect.x += self.move_value
        self.player_y = player_rect.y 
        self.hitbox.center = self.rect.center

class Friendly_Missiles(Missiles):
    def __init__(self, player_jet):
        super().__init__(player_jet.sprite.rect)
        self.move_value = 10

class Enemy_Missiles(Missiles):
    def __init__(self, enemy_jet):
        super().__init__(enemy_jet.rect)
        self.move_value = -10
        self.image = pygame.transform.rotate(self.missile, 180)
  
class Enemies(pygame.sprite.Sprite):
    current_time = pygame.time.get_ticks()
    def __init__(self,type):
        super().__init__()

        if type == "F-16":
            fly_1 = pygame.image.load("graphics/Jets/F-16.png").convert_alpha()
            fly_1 = pygame.transform.rotozoom(fly_1,0,0.11)
            fly_2 = fly_1
            self.frames = [fly_1, fly_2]
            y_pos = random.randint(100,350)
            self.missile_counter = 0
        elif type == "snake":
            snake_1 = pygame.image.load("graphics/Snake/Snake_1.png").convert_alpha()
            snake_2 = pygame.image.load("graphics/Snake/Snake_2.png").convert_alpha()
            snake_3 = pygame.image.load("graphics/Snake/Snake_3.png").convert_alpha()
            self.frames = [snake_1, snake_2, snake_3]
            y_pos = 310
        else:
            snail_1 = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
            snail_2 = pygame.image.load("graphics/snail/snail2.png").convert_alpha()
            self.frames = [snail_1, snail_2]
            y_pos = 300

        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (random.randint(900,1100), y_pos))
        self.animation_index_snake = 0
        self.hitbox = self.rect.inflate(-16, -10)

    def animation_state(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames): self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]

        #Snake

        self.animation_index_snake += 0.1
        if self.animation_index_snake >= len(self.frames): self.animation_index_snake = 0
        self.image = self.frames[int(self.animation_index_snake)]

    def update(self):
        self.animation_state()
        self.rect.x -=5
        self.hitbox.center = self.rect.center
        self.destroy

    def destroy(self):
        if self.rect.x <= -100:
            self.kill()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, enemy_jet):
        super().__init__()
        self.start_time = pygame.time.get_ticks()
        self.explosion = pygame.image.load("graphics/explosion.png")
        self.explosion = pygame.transform.rotozoom(self.explosion,0,0.7)
        explosion_x = enemy_jet.rect.x
        explosion_y = enemy_jet.rect.y
        self.scale = 1.00
        self.interval = 1000
        self.rect = self.explosion.get_rect(center = (explosion_x,explosion_y))
        self.image = self.explosion
        print("Explosion at: ")
        print(f"{explosion_x}  {explosion_y}")
        self.last_expand_time = pygame.time.get_ticks()

        
    def update(self):
        current_time = pygame.time.get_ticks()
        
        # Trigger once every 1000ms (1 second)
        if current_time - self.last_expand_time >= self.interval:
            self.last_expand_time = current_time
            self.expand_5_percent()

    def expand_5_percent(self):
        if self.scale < 5.0:  # Optional maximum size cap
            self.scale *= 1.15
            old_center = self.rect.center
            self.image = pygame.transform.scale_by(self.explosion, self.scale)
            self.rect = self.image.get_rect(center=old_center)



    
            


def display_score():
    score_surf = test_font.render(f"Score: {score}", False,(64,64,64))
    score_rect = score_surf.get_rect(center = (400,50))
    screen.blit(score_surf,score_rect)

def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -=1

            if obstacle_rect.bottom == 300: screen.blit(snail_surf,obstacle_rect)
            else: screen.blit(fly_surf, obstacle_rect)

        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -100]

        return obstacle_list
    else: return []

#def collisions(player,obstacles):
    #if obstacles:
    #    for obstacle_rect in obstacles:
    #        if player.colliderect(obstacle_rect): return False
    #return True

def missile_collisions():
    for missile in missiles:

        hit_enemies = pygame.sprite.spritecollide(missile, obstacle_group, dokill=True, collided=collide_hitbox)
        if hit_enemies:

            explosions.add(Explosion(missile))
            print("explosion added")
            global score
            score +=  100
            missile.kill()


    hit_friendly = pygame.sprite.spritecollide(player.sprite, enemy_missiles, dokill=False, collided=collide_hitbox)
    if hit_friendly:
              
        score = 0
        enemy_missiles.empty()
        obstacle_group.empty()
        missiles.empty()
        enemy_missiles.empty()
        explosions.empty()
        global game_active
        game_active = False

def explosion_check():
    current_time = pygame.time.get_ticks()
    for explosion in explosions:
        if explosion.start_time + 3000 < current_time:
            print("explosion killed")
            explosion.kill()


def collide_hitbox(sprite_a, sprite_b):
    return sprite_a.hitbox.colliderect(sprite_b.hitbox)


def mid_air_collisions():
    if pygame.sprite.spritecollide(player.sprite,obstacle_group,False, collided=collide_hitbox):
        obstacle_group.empty()
        return False
    else: return True

def player_animation():
    #play walking animation uf player is on the floor
    global player_surf, player_index

    if player_rect.bottom < 300:
        player_surf = player_jump
    else:
        player_index += 0.1
        if player_index >= len(player_walk):player_index = 0
        player_surf = player_walk[int(player_index)]





pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font("font/Pixeltype.ttf", 50)
game_active = False
start_time = 0


bg_music = pygame.mixer.Sound("audio/music.wav")
bg_music.set_volume(0.1)
bg_music.play(loops = -1)

player = pygame.sprite.GroupSingle()
player.add(Player())

missiles = pygame.sprite.Group()

enemy_missiles = pygame.sprite.Group()

explosions = pygame.sprite.Group()

obstacle_group = pygame.sprite.Group()

sky_surface = pygame.image.load("graphics/Sky.png").convert()
ground_surface = pygame.image.load("graphics/ground.png").convert()

#score_surf = test_font.render("My game", False, (64,64,64))
#score_rect = score_surf.get_rect(center = (400,50))

#obstacles
snail_frame_1 = pygame.image.load("graphics/snail/snail1.png").convert_alpha()
snail_frame_2 = pygame.image.load("graphics/snail/snail2.png").convert_alpha()
snail_frames = [snail_frame_1,snail_frame_2]
snail_frame_index = 0
snail_surf = snail_frames[snail_frame_index]

snail_rect = snail_surf.get_rect(bottomright = (600,300))

fly_frame_1 = pygame.image.load("graphics/Fly/Fly1.png").convert_alpha()
fly_frame_2 = pygame.image.load("graphics/Fly/Fly2.png").convert_alpha()
fly_frames = [fly_frame_1, fly_frame_2]
fly_frame_index = 0
fly_surf = fly_frames[fly_frame_index]

obstacle_rect_list = []

player_walk_1 = pygame.image.load("graphics/Player/player_walk_1.png").convert_alpha()
player_walk_2 = pygame.image.load("graphics/Player/player_walk_2.png").convert_alpha()
player_walk = [player_walk_1,player_walk_2]
player_index = 0
player_jump = pygame.image.load("graphics/Player/jump.png").convert_alpha()

player_surf = player_walk[player_index]
player_rect = player_surf.get_rect(midbottom = (80,300))
player_gravity = 0


_player = Player()

#Intro Screen
player_stand = pygame.image.load("graphics/Jets/F-35V3.png").convert_alpha()
player_stand = pygame.transform.rotozoom(player_stand,0,0.2)
player_stand_rect = player_stand.get_rect(center = (400,200))

#Timer
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1500)

snail_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(snail_animation_timer, 500)

fly_animation_timer = pygame.USEREVENT + 3
pygame.time.set_timer(fly_animation_timer, 200)

#Keep the window running
while True:

    #print(player_rect.bottom)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            game_active = mid_air_collisions() 
            missile_collisions()
            explosion_check()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if player_rect.collidepoint(event.pos) and player_rect.bottom >= 300:
                    print("player clicked")
                    player_gravity = -20              
            if event.type == pygame.KEYDOWN:
                #player_rect= player.rect
                if event.key == pygame.K_SPACE:
                    
                    missiles.add(Friendly_Missiles(player))
            
            if event.type == obstacle_timer:
                obstacle_group.add(Enemies(choice(["F-16"])))
            
            for jet in obstacle_group:
                if jet.rect.x <= 750 and jet.missile_counter < 1:
                    enemy_missiles.add(Enemy_Missiles(jet))
                    jet.missile_counter = +1
                    
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                snail_rect.left = 800
                start_time = int(pygame.time.get_ticks() / 1000)
                #if randint(0,2): obstacle_rect_list.append(snail_surf.get_rect(bottomright = (randint(900,1100),300)))
                #else: obstacle_rect_list.append(fly_surf.get_rect(bottomright = (randint(900,1100),210)))

        if event.type == snail_animation_timer:
            if snail_frame_index == 0: snail_frame_index = 1
            else: snail_frame_index = 0
            snail_surf = snail_frames[snail_frame_index]

        if event.type == fly_animation_timer:
                    if fly_frame_index == 0: fly_frame_index = 1
                    else: fly_frame_index = 0
                    fly_surf = fly_frames[fly_frame_index]


            
    if game_active:
        screen.blit(sky_surface,(0,0))
        screen.blit(ground_surface,(0,300))
#        pygame.draw.rect(screen,"#c0e8ec", score_rect)
#        pygame.draw.rect(screen,"#c0e8ec", score_rect,10)
#        screen.blit(score_surf,score_rect)
        display_score()
        

        #snail_rect.x -=5
        #if snail_rect.right <= 0:  snail_rect.left = 800
        #screen.blit(snail_surf,(snail_rect))

        #player
        player_animation()
        #player_gravity += 1
        #player_rect.y += player_gravity
        #if player_rect.bottom >= 300: player_rect.bottom = 300
        #keys = pygame.key.get_pressed()  
        #screen.blit(player_surf,(player_rect))
        player.draw(screen)
        player.update()
        if missiles:
            missiles.draw(screen)
            missiles.update()

        if enemy_missiles:
            enemy_missiles.draw(screen)
            enemy_missiles.update()

        if explosions:
            explosions.draw(screen)
            explosions.update()


        obstacle_group.draw(screen)
        obstacle_group.update()
        
        #Obstacle movement
        #obsticale_rect_list = obstacle_movement(obstacle_rect_list)

        #collision
        #game_active = collision_sprite()
        #game_active = collisions(player_rect, obstacle_rect_list)

    else:
       screen.fill((94,129,162))
       screen.blit(player_stand,player_stand_rect)
       obstacle_rect_list.clear()
       player_rect.midbottom = (80,300)
       player_gravity = 0

       welcome_surf = test_font.render("F-35 Stealth Intercept", False, (111,196,169),)
       welcome_rect = welcome_surf.get_rect(center = (400,100))
       screen.blit(welcome_surf,welcome_rect)
       instructions_surf = test_font.render("Press any key to begin", False, (111,196,169))
       instructions_rect = instructions_surf.get_rect(center = (400,330))

       score_message = test_font.render(f"Your score: {score}",False,(111,196,169))
       score_message_rect = score_message.get_rect(center = (400,330))

       if score == 0: screen.blit(instructions_surf, instructions_rect)
       else: screen.blit(score_message, score_message_rect)
       


    pygame.display.update()
    clock.tick(60)