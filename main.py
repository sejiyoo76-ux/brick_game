import pygame
import sys

# =====================
# 1. 초기화
# =====================
pygame.init()
pygame.mixer.init()

screen_width = 600
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("벽돌 깨기 - 8bit Edition")

# =====================
# 2. 배경 음악
# =====================
pygame.mixer.music.load("bgm.mp3")  # 8비트 음악 파일
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)  # 무한 반복

# =====================
# 3. 색상 & 폰트
# =====================
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (255, 80, 80)
GREEN = (0, 255, 120)

font = pygame.font.SysFont(None, 36)

# =====================
# 4. 게임 변수
# =====================
score = 0
chance = 5

# =====================
# 5. 패들
# =====================
paddle = pygame.Rect(screen_width // 2 - 50, screen_height - 50, 100, 15)
paddle_speed = 8

# =====================
# 6. 공
# =====================
ball_radius = 10
ball_speed = [5, -5]
ball = pygame.Rect(
    screen_width // 2,
    screen_height - 70,
    ball_radius * 2,
    ball_radius * 2
)

# =====================
# 7. 벽돌
# =====================
brick_rows = 5
brick_cols = 6
brick_width = 90
brick_height = 30
brick_padding = 10
brick_offset_top = 50
brick_offset_left = 5

bricks = []
for r in range(brick_rows):
    for c in range(brick_cols):
        x = c * (brick_width + brick_padding) + brick_offset_left
        y = r * (brick_height + brick_padding) + brick_offset_top
        bricks.append(pygame.Rect(x, y, brick_width, brick_height))

clock = pygame.time.Clock()

# =====================
# 8. 게임 루프
# =====================
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # --- 패들 이동 ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle.right < screen_width:
        paddle.x += paddle_speed

    # --- 공 이동 ---
    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    # --- 벽 충돌 ---
    if ball.left <= 0 or ball.right >= screen_width:
        ball_speed[0] *= -1
    if ball.top <= 0:
        ball_speed[1] *= -1

    # --- 바닥 충돌 (기회 감소) ---
    if ball.bottom >= screen_height:
        chance -= 1
        if chance < 0:
            pygame.mixer.music.stop()
            print("❌ 실패! 게임 오버")
            pygame.quit()
            sys.exit()

        # 공 리셋
        ball.x = screen_width // 2
        ball.y = screen_height - 70
        ball_speed = [5, -5]

    # --- 패들 충돌 ---
    if ball.colliderect(paddle):
        ball_speed[1] *= -1
        ball.bottom = paddle.top

    # --- 벽돌 충돌 ---
    for brick in bricks[:]:
        if ball.colliderect(brick):
            bricks.remove(brick)
            ball_speed[1] *= -1
            score += 1

            # 10점마다 속도 증가
            if score % 10 == 0:
                ball_speed[0] *= 1.2
                ball_speed[1] *= 1.2

            # 30점 성공
            if score >= 30:
                pygame.mixer.music.stop()
                print("🎉 게임 성공!")
                pygame.quit()
                sys.exit()
            break

    # =====================
    # 9. 화면 그리기
    # =====================
    screen.fill(BLACK)

    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.ellipse(screen, RED, ball)

    for brick in bricks:
        pygame.draw.rect(screen, GREEN, brick)

    score_text = font.render(f"Score: {score}", True, WHITE)
    chance_text = font.render(f"Chance: {chance}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(chance_text, (450, 10))

    pygame.display.flip()
    clock.tick(60)
