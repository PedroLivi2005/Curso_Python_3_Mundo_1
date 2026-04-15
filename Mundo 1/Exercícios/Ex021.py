import pygame
pygame.init()
pygame.mixer.music.load('musica_teste.mp3')  # Corrigido
pygame.mixer.music.play()
pygame.event.wait()
input()
pygame.event.wait()
