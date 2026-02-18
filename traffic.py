import pygame.sprite

SCREEN_HEIGHT = 900


class TrafficCar(pygame.sprite.Sprite):
    def __init__(self, image, position, speed, direction="down"):
        """
        direction: "down"
                   "up"
        """
        super().__init__()
        self.speed = speed
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = position
        self.direction = direction

    def remove(self):
        if self.direction == "down" and self.rect.top > SCREEN_HEIGHT + 50:
            self.kill()
        elif self.direction == "up" and self.rect.bottom < -50:
            self.kill()

    def update(self, all_traffic=None):
        if all_traffic:
            for other in all_traffic:
                if other is self:
                    continue
                if other.direction != self.direction:
                    continue
                if abs(other.rect.centerx - self.rect.centerx) > 50:
                    continue
                if self.direction == "down" and 0 < other.rect.centery - self.rect.centery < 120:
                    self.speed = min(self.speed, other.speed)
                elif self.direction == "up" and 0 < self.rect.centery - other.rect.centery < 120:
                    self.speed = min(self.speed, other.speed)

        if self.direction == "down":
            self.rect.y += self.speed
        else:
            self.rect.y -= self.speed
        self.remove()
