import pygame.key
import pygame

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 900


class MyCar:
    def __init__(self, position, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = position
        self.hitbox = self.rect.inflate(-20, -20)
        self.game_status = 'game'
        self.hp = 3
        self.speed_x = 4
        self.speed_y = 4

    def border(self):
        if self.rect.right > SCREEN_WIDTH - 5:
            self.rect.right = SCREEN_WIDTH - 5
        if self.rect.left < 5:
            self.rect.left = 5
        if self.rect.top < 100:
            self.rect.top = 100
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def move(self):
        key = pygame.key.get_pressed()

        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.rect.x -= self.speed_x
        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.rect.x += self.speed_x
        if key[pygame.K_w] or key[pygame.K_UP]:
            self.rect.y -= self.speed_y
        if key[pygame.K_s] or key[pygame.K_DOWN]:
            self.rect.y += self.speed_y

        self.border()
        self.hitbox.center = self.rect.center

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def crash(self, sound, traffic_cars):
        for car in traffic_cars:
            traffic_hitbox = car.rect.inflate(-16, -16)
            if traffic_hitbox.colliderect(self.hitbox):
                sound.play()
                self.hp -= 1
                car.kill()

                if self.hp <= 0:
                    self.game_status = 'game_over'
