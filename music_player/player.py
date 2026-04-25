import os
import pygame


class MusicPlayer:
    def __init__(self, music_folder):
        self.music_folder = music_folder
        self.playlist = self.load_playlist()
        self.current_index = 0
        self.is_playing = False

        pygame.mixer.init()

    def load_playlist(self):
        supported_formats = (".mp3", ".wav", ".ogg")
        tracks = []

        if os.path.exists(self.music_folder):
            for file_name in os.listdir(self.music_folder):
                if file_name.lower().endswith(supported_formats):
                    tracks.append(os.path.join(self.music_folder, file_name))

        tracks.sort()
        return tracks

    def get_current_track_name(self):
        if not self.playlist:
            return "No tracks found"
        return os.path.basename(self.playlist[self.current_index])

    def play(self):
        if not self.playlist:
            return

        pygame.mixer.music.load(self.playlist[self.current_index])
        pygame.mixer.music.play()
        self.is_playing = True

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False

    def next_track(self):
        if not self.playlist:
            return

        self.current_index = (self.current_index + 1) % len(self.playlist)
        self.play()

    def previous_track(self):
        if not self.playlist:
            return

        self.current_index = (self.current_index - 1) % len(self.playlist)
        self.play()

    def get_position_seconds(self):
        pos_ms = pygame.mixer.music.get_pos()
        if pos_ms == -1:
            return 0
        return pos_ms // 1000