import pygame

clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((600, 350))
pygame.display.set_caption("Pygame Game")
icon = pygame.image.load('images/icon.png')
pygame.display.set_icon(icon)

square = pygame.Surface((200, 200))
square.fill('red')

bg = pygame.image.load('images/background.png')

walk_left = [
    pygame.image.load('images/player_left/walk_left_0.png').convert_alpha(),
    pygame.image.load('images/player_left/walk_left_1.png').convert_alpha(),
    pygame.image.load('images/player_left/walk_left_2.png').convert_alpha(),
    pygame.image.load('images/player_left/walk_left_3.png').convert_alpha(),
]
walk_right = [
    pygame.image.load('images/player_right/walk_right_0.png').convert_alpha(),
    pygame.image.load('images/player_right/walk_right_1.png').convert_alpha(),
    pygame.image.load('images/player_right/walk_right_2.png').convert_alpha(),
    pygame.image.load('images/player_right/walk_right_3.png').convert_alpha(),
]

ghost = pygame.image.load('images/ghost.png').convert_alpha()
ghost = pygame.transform.scale(ghost, (50, 50))
ghost_x = 620
ghost_list_in_game = []

player_anim_count = 0
bg_x = 0

player_speed = 5
player_x = 150
player_y = 250

is_jump = False
jump_count = 8

bg_sound = pygame.mixer.Sound('sounds/bg_sound.mp3')
bg_sound.set_volume(0.25)
bg_sound.play()

ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 2500)

label = pygame.font.Font('fonts/Roboto_Condensed-Black.ttf', 40)
lose_label = label.render('GAME OVER', False, (193, 196, 199))
restart_label = label.render('RESTART', False, (115, 132, 148))
restart_label_rect = restart_label.get_rect(topleft=(180, 200))

bullet_left = 5
bullet = pygame.image.load('images/bullet.png').convert_alpha()
bullet = pygame.transform.scale(bullet, (20, 20))
bullets = []

gameplay = True

running = True
while running:

    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 618, 0))
    if gameplay:
        player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))

        if ghost_list_in_game:
            for (i, el) in enumerate(ghost_list_in_game):
                screen.blit(ghost, el)
                el.x -= 10
                if el.x < 0:
                    ghost_list_in_game.remove(el)
                if player_rect.colliderect(el):
                    gameplay = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            screen.blit(walk_left[player_anim_count], (player_x, player_y))
        else:
            screen.blit(walk_right[player_anim_count], (player_x, player_y))
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 0:
            player_x -= player_speed
        elif (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_x <= 550:
            player_x += player_speed

        if not is_jump:
            if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
                is_jump = True
        else:
            if jump_count >= -8:
                if jump_count > 0:
                    player_y -= (jump_count ** 2) / 2
                else:
                    player_y += (jump_count ** 2) / 2
                jump_count -= 1
            else:
                is_jump = False
                jump_count = 8

        if player_anim_count == 3:
            player_anim_count = 0
        else:
            player_anim_count += 1

        bg_x -= 2
        if bg_x == -618:
            bg_x = 0

        if bullets:
            for (i, el) in enumerate(bullets):
                screen.blit(bullet, el)
                el.x += 4
                if el.x > 630:
                    bullets.pop(i)

                if ghost_list_in_game:
                    for (index, ghost_el) in enumerate(ghost_list_in_game):
                        if el.colliderect(ghost_el):
                            ghost_list_in_game.pop(index)
                            bullets.pop(i)
    else:
        screen.fill('black')
        screen.blit(lose_label, (180, 100))
        screen.blit(restart_label, restart_label_rect)

        mouse = pygame.mouse.get_pos()
        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gameplay = True
            player_x = 150
            ghost_list_in_game.clear()
            bullets.clear()
            bullet_left = 5

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        if event.type == ghost_timer:
            ghost_list_in_game.append(ghost.get_rect(topleft=(620, 250)))
        if gameplay and event.type == pygame.KEYUP and event.key == pygame.K_b and bullet_left > 0:
            bullets.append(bullet.get_rect(topleft=(player_x + 30, player_y + 10)))
            bullet_left -= 1

    clock.tick(15)