import pygame
import button
from Nivel1 import nivel1
from Nivel2 import nivel2
from Nivel3 import nivel3
pygame.init()
#Crea la ventana del menu
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Menu principal")

#Variables del juegocode
game_paused = False
menu_state = "main"

#Define las fuentes
font = pygame.font.SysFont("arialblack", 40)

#Define los colores
TEXT_COL = (255, 255, 255)

#Carga las imagenes de los botones
resume_img = pygame.image.load("images/button_resume.png").convert_alpha()
options_img = pygame.image.load("images/button_options.png").convert_alpha()
quit_img = pygame.image.load("images/button_quit.png").convert_alpha()
video_img = pygame.image.load('images/button_video.png').convert_alpha()
audio_img = pygame.image.load('images/button_audio.png').convert_alpha()
keys_img = pygame.image.load('images/button_keys.png').convert_alpha()
back_img = pygame.image.load('images/button_back.png').convert_alpha()
b1_img = pygame.image.load('images/b1.png').convert_alpha()
b2_img = pygame.image.load('images/b2.png').convert_alpha()
b3_img = pygame.image.load('images/b3.png').convert_alpha()

#Crea las instancias de los botones
resume_button = button.Button(320, 125, resume_img, 1)
options_button = button.Button(297, 250, options_img, 1)
quit_button = button.Button(336, 375, quit_img, 1)
video_button = button.Button(226, 75, video_img, 1)
audio_button = button.Button(225, 200, audio_img, 1)
keys_button = button.Button(246, 325, keys_img, 1)
back_button = button.Button(10, 470, back_img, 1)
b1_button = button.Button(10, 10, b1_img, 1)
b2_button = button.Button(10, 82, b2_img, 1)
b3_button = button.Button(10, 170, b3_img, 1)


def draw_text(text, font, text_col, x, y):
  img = font.render(text, True, text_col)
  screen.blit(img, (x, y))

bg_image=pygame.image.load("images/fondo_menu.png").convert()
instrucc_image=pygame.image.load("instrucc.png").convert_alpha()
#Loop del juego
run = True
while run:
  screen.blit(bg_image,[0,0])
  #Revisa si el juego está pausado
  if game_paused == True:
    #Revisa el estado del menu
    if menu_state == "main":
      #Dibuja boton de pausa
      if resume_button.draw(screen):
        menu_state = "resume"
      if options_button.draw(screen):
        menu_state = "options"
      if quit_button.draw(screen):
        run = False
    #Verifica si el menu de niveles está abierto
    if menu_state == "resume":
        if b1_button.draw(screen):
            menu_state = "nivel1"
        if b2_button.draw(screen):
            menu_state = "nivel2"
        if b3_button.draw(screen):
            menu_state = "nivel3"
        if back_button.draw(screen):
            menu_state = "main"
    if menu_state == "nivel1":
        nivel1()
    if menu_state == "nivel2":
        nivel2()
    if menu_state == "nivel3":
        nivel3()
    #Verifica si el menu de opciones está abierto
    if menu_state == "options":
      #Dibuja diferentes botones de opción
      if video_button.draw(screen):
          menu_state = "instrucciones"
      if audio_button.draw(screen):
        print("Audio Settings")
      if keys_button.draw(screen):
        print("Change Key Bindings")
      if back_button.draw(screen):
        menu_state = "main"
    if menu_state == "instrucciones":
        screen.blit(instrucc_image,(0,0))
        if back_button.draw(screen):
            menu_state = "options"
  else:
    draw_text("Presiona ESPACIO para empezar", font, TEXT_COL, 170, 310)

  #Gestor de eventos
  for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_SPACE:
        game_paused = True
    if event.type == pygame.QUIT:
      run = False

  pygame.display.update()

pygame.quit()
