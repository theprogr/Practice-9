import os
import pygame
from player import MusicPlayer

pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 255)
GRAY = (220, 220, 220)

font = pygame.font.SysFont("arial", 28)
small_font = pygame.font.SysFont("arial", 22)
clock = pygame.time.Clock()

music_folder = os.path.join(os.path.dirname(__file__), "music")
player = MusicPlayer(music_folder)

running = True
while running:
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                player.play()
            elif event.key == pygame.K_s:
                player.stop()
            elif event.key == pygame.K_n:
                player.next_track()
            elif event.key == pygame.K_b:
                player.previous_track()
            elif event.key == pygame.K_q:
                running = False

    screen.fill(WHITE)

    title = font.render("Music Player", True, BLUE)
    controls = small_font.render("P = Play | S = Stop | N = Next | B = Previous | Q = Quit", True, BLACK)
    track = small_font.render(f"Current Track: {player.get_current_track_name()}", True, BLACK)
    status = small_font.render(
        f"Status: {'Playing' if player.is_playing else 'Stopped'}",
        True,
        BLACK
    )
    position = small_font.render(
        f"Position: {player.get_position_seconds()} sec",
        True,
        BLACK
    )

    screen.blit(title, (40, 40))
    screen.blit(controls, (40, 110))
    screen.blit(track, (40, 180))
    screen.blit(status, (40, 230))
    screen.blit(position, (40, 280))

    if not player.playlist:
        warning = small_font.render("Add .mp3, .wav, or .ogg files to the music folder.", True, (200, 0, 0))
        screen.blit(warning, (40, 340))

    pygame.display.flip()

pygame.quit()