from pygame import*

back = (114, 47,55)
win_width = 600
win_height = 500

window = display.set_mode((win_width, win_height))
window.fill(back)

class GameSprite(sprite.Sprite):
    def __init__(self,player_image, player_x, player_y, player_speed , player_width = 50, player_height = 50):
        super().__init__()
        self.image = transform.scale(image.load(player_image),(player_width,player_height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed ,player_width = 50, player_height = 50)
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 455:
            self.rect.y += self.speed

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 455:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed ,player_width = 50, player_height = 50)
        self.Hdirection = 1
        self.Vdirection = 1
    def move(self):
        self.rect.y += (self.speed*self.Vdirection)
        self.rect.x += (self.speed*self.Hdirection)
    def hitPlayer(self):
        self.Hdirection *= -1
        self.Vdirection *= -1
    def wall(self):
        self.Vdirection *= -1

font.init()
font1 = font.Font(None,35)
lose1 = font1.render("PLAYER 1 LOSE!!", True, (255,255,255))
lose2 = font1.render("PLAYER 2 LOSE!!", True, (225,225,225))

player1 = Player("ping_pong.png",20,20,10)
player2 = Player("ping_pong.png",565,20,10)
ball = Ball("ball.png",200,200,3)

clock = time.Clock()
FPS = 60
game = True

while game:
    window.fill(back)
    for e in event.get():
        if e.type == QUIT:
            game = False

    player1.update_l()
    player2.update_r()
    ball.move()
    if ball.rect.y == 5:
        ball.wall()
    elif ball.rect.y > 475:
        ball.rect.y = 475
        ball.wall()
    elif ball.rect.colliderect(player1) or ball.rect.colliderect(player2):
        ball.hitPlayer()
   
    player1.reset()
    player2.reset()
    ball.reset()

    if ball.rect.x < 0:
        window.blit(lose1,(200,200))
    elif ball.rect.x > 700:
        window.blit(lose2,(200,200))
    
    display.update()
    clock.tick(FPS)


