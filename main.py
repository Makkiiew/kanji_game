import pygame
import sys

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("notosanscjkjp", 60)


def main():
    current_kanji = "食べる"
    current_input = ""
    score = 0
    running = True
    
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    current_input = current_input[:-1]
                elif event.key == pygame.K_RETURN:
                    current_input += event.unicode
                    if current_input == current_kanji:
                        score += 100
                        current_input = ""
                else:
                    current_input += event.unicode

        screen.fill((255, 255, 255))
        kanji_surface = font.render(current_kanji, True, (0, 0, 0))
        screen.blit(kanji_surface, (100, 100))
        input_surface = font.render(current_input, True, (50, 50, 200))
        screen.blit(input_surface, (100, 250))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

