import math
import random
import sys

import pygame


WIDTH, HEIGHT = 900, 650
FPS = 60
PADDLE_W, PADDLE_H = 120, 16
BALL_R = 9
BRICK_ROWS, BRICK_COLS = 6, 10
MAX_LEVELS = 5
BRICK_W, BRICK_H = 76, 24
BRICK_GAP = 8
BRICK_TOP = 92
BRICK_LEFT = (WIDTH - (BRICK_COLS * BRICK_W + (BRICK_COLS - 1) * BRICK_GAP)) // 2

BG = (12, 18, 38)
WHITE = (240, 246, 255)
MUTED = (150, 166, 197)
CYAN = (65, 225, 245)
PINK = (255, 91, 145)
GOLD = (255, 206, 92)
BRICK_COLORS = [(255, 95, 115), (255, 148, 91), (255, 205, 89),
                (91, 220, 161), (75, 190, 245), (171, 125, 255)]


def draw_text(surface, font, text, color, center):
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))


def make_bricks(level):
    bricks = []
    for row in range(BRICK_ROWS):
        for col in range(BRICK_COLS):
            rect = pygame.Rect(BRICK_LEFT + col * (BRICK_W + BRICK_GAP),
                               BRICK_TOP + row * (BRICK_H + BRICK_GAP),
                               BRICK_W, BRICK_H)
            # Later levels add a few tougher bricks.
            hp = 2 if level > 1 and (row + col + level) % 7 == 0 else 1
            bricks.append({"rect": rect, "hp": hp, "color": BRICK_COLORS[row]})
    return bricks


def reset_ball(paddle, level):
    speed = min(6.2 + (level - 1) * 0.55, 9.5)
    return [float(paddle.centerx), float(paddle.top - BALL_R - 2)], [speed * 0.65, -speed]


def main():
    pygame.init()
    pygame.display.set_caption("打磚塊  |  BRICK BREAKER")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("microsoftjhenghei,arial", 24, bold=True)
    small = pygame.font.SysFont("microsoftjhenghei,arial", 17)
    big = pygame.font.SysFont("microsoftjhenghei,arial", 52, bold=True)

    paddle = pygame.Rect(WIDTH // 2 - PADDLE_W // 2, HEIGHT - 55, PADDLE_W, PADDLE_H)
    ball, velocity = reset_ball(paddle, 1)
    bricks = make_bricks(1)
    score, lives, level = 0, 3, 1
    state = "ready"
    trail = []
    running = True

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.03)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_p and state == "playing":
                    state = "paused"
                elif event.key == pygame.K_p and state == "paused":
                    state = "playing"
                elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    if state in ("ready", "paused"):
                        state = "playing"
                    elif state in ("won", "lost"):
                        score, lives, level = 0, 3, 1
                        paddle.centerx = WIDTH // 2
                        ball, velocity = reset_ball(paddle, level)
                        bricks = make_bricks(level)
                        trail.clear()
                        state = "ready"

        keys = pygame.key.get_pressed()
        direction = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
        paddle.x += int(direction * 520 * dt)
        paddle.x = max(22, min(WIDTH - 22 - paddle.width, paddle.x))

        if state == "playing":
            ball[0] += velocity[0] * 60 * dt
            ball[1] += velocity[1] * 60 * dt
            bx, by = ball
            if bx - BALL_R <= 12:
                ball[0] = 12 + BALL_R
                velocity[0] = abs(velocity[0])
            elif bx + BALL_R >= WIDTH - 12:
                ball[0] = WIDTH - 12 - BALL_R
                velocity[0] = -abs(velocity[0])
            if by - BALL_R <= 58:
                ball[1] = 58 + BALL_R
                velocity[1] = abs(velocity[1])

            ball_rect = pygame.Rect(int(ball[0] - BALL_R), int(ball[1] - BALL_R), BALL_R * 2, BALL_R * 2)
            if ball_rect.colliderect(paddle) and velocity[1] > 0:
                offset = (ball[0] - paddle.centerx) / (paddle.width / 2)
                speed = max(6.5, math.hypot(*velocity))
                angle = offset * 1.05
                velocity[0] = speed * math.sin(angle)
                velocity[1] = -abs(speed * math.cos(angle))
                ball[1] = paddle.top - BALL_R - 1

            for brick in bricks[:]:
                rect = brick["rect"]
                if ball_rect.colliderect(rect):
                    overlap_left = ball_rect.right - rect.left
                    overlap_right = rect.right - ball_rect.left
                    overlap_top = ball_rect.bottom - rect.top
                    overlap_bottom = rect.bottom - ball_rect.top
                    if min(overlap_left, overlap_right) < min(overlap_top, overlap_bottom):
                        velocity[0] *= -1
                    else:
                        velocity[1] *= -1
                    brick["hp"] -= 1
                    score += 20 if brick["hp"] == 0 else 8
                    if brick["hp"] <= 0:
                        bricks.remove(brick)
                    break

            trail.append((int(ball[0]), int(ball[1])))
            if len(trail) > 7:
                trail.pop(0)
            if ball[1] - BALL_R > HEIGHT:
                lives -= 1
                if lives <= 0:
                    state = "lost"
                else:
                    ball, velocity = reset_ball(paddle, level)
                    state = "ready"
            if not bricks:
                if level >= MAX_LEVELS:
                    state = "won"
                else:
                    level += 1
                    bricks = make_bricks(level)
                    ball, velocity = reset_ball(paddle, level)
                    state = "ready"

        screen.fill(BG)
        # Soft background stars.
        for i in range(36):
            x = (i * 137 + 37) % WIDTH
            y = (i * 83 + 21) % HEIGHT
            pygame.draw.circle(screen, (28, 39, 67), (x, y), 1)
        pygame.draw.line(screen, (42, 59, 92), (18, 58), (WIDTH - 18, 58), 1)

        screen.blit(font.render(f"分數  {score:05d}", True, WHITE), (26, 19))
        draw_text(screen, small, f"關卡  {level}", MUTED, (WIDTH // 2, 33))
        screen.blit(small.render("生命", True, MUTED), (WIDTH - 118, 25))
        for i in range(lives):
            pygame.draw.circle(screen, PINK, (WIDTH - 47 - i * 23, 33), 7)

        for brick in bricks:
            rect, color = brick["rect"], brick["color"]
            pygame.draw.rect(screen, color, rect, border_radius=6)
            pygame.draw.rect(screen, tuple(min(255, c + 42) for c in color), (rect.x + 3, rect.y + 2, rect.w - 6, 4), border_radius=3)
            if brick["hp"] > 1:
                pygame.draw.circle(screen, WHITE, rect.center, 3)

        pygame.draw.rect(screen, (30, 53, 84), (paddle.x - 4, paddle.y + 3, paddle.w + 8, paddle.h + 8), border_radius=11)
        pygame.draw.rect(screen, CYAN, paddle, border_radius=9)
        for i, (tx, ty) in enumerate(trail):
            pygame.draw.circle(screen, (42, 125, 174), (tx, ty), max(2, BALL_R - (len(trail) - i)))
        pygame.draw.circle(screen, WHITE, (int(ball[0]), int(ball[1])), BALL_R)
        pygame.draw.circle(screen, CYAN, (int(ball[0]), int(ball[1])), BALL_R, 2)

        overlay_title = None
        overlay_sub = None
        if state == "ready":
            overlay_title = "準備好了嗎？"
            overlay_sub = "按 空白鍵 開始  ·  ← → 或 A D 移動"
        elif state == "paused":
            overlay_title = "暫停中"
            overlay_sub = "按 P 或 空白鍵 繼續"
        elif state == "won":
            overlay_title = "太棒了！全部清除"
            overlay_sub = "按 空白鍵 再玩一次"
        elif state == "lost":
            overlay_title = "遊戲結束"
            overlay_sub = "按 空白鍵 再試一次"
        if overlay_title:
            shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            shade.fill((4, 8, 22, 155))
            screen.blit(shade, (0, 0))
            draw_text(screen, big, overlay_title, WHITE, (WIDTH // 2, HEIGHT // 2 - 28))
            draw_text(screen, small, overlay_sub, CYAN, (WIDTH // 2, HEIGHT // 2 + 28))

        if state != "won" and not bricks and state != "lost":
            state = "won"
        pygame.display.flip()

    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
