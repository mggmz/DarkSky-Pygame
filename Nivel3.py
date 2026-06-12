import pygame, random, sys, time
def nivel3():
#Variables a necesitar
    ancho = 800
    altura = 600
    negro = (0,0,0) #color negro 
    blanco = (255,255,255) #Color blanco
    pygame.init() # Inicia la libreria pygame
#-------Sonidos-------------
    pygame.mixer.init() #Inicia la libreria de sonidos de pygame
    pygame.mixer.music.load("Otra musica.mp3")#Se introduce la musica, se activa la musica y se modifica el volumen que queremos.
    pygame.mixer.music.play(1)
    pygame.mixer.music.set_volume(0.5)
    sol = pygame.mixer.Sound("salto.wav") #Se declara para despues ponerla en la funcion de saltar.
    pygame.mixer.Sound.set_volume(sol,0.2)
    EnemieDie = pygame.mixer.Sound("EnemyDie.wav")
    pygame.mixer.Sound.set_volume(EnemieDie,0.2)
    Golpe = pygame.mixer.Sound("Golpe.wav")
    pygame.mixer.Sound.set_volume(Golpe,0.2)
    disparo = pygame.mixer.Sound("1.wav")
    pygame.mixer.Sound.set_volume(disparo,0.2)
    VidaBaja = pygame.mixer.Sound("Vidabaja.wav")
    pygame.mixer.Sound.set_volume(VidaBaja,0.2)
    pantalla = pygame.display.set_mode((ancho, altura))
    pygame.display.set_caption("Dark Sky")
    icono = pygame.image.load("player50.png")
    pygame.display.set_icon(icono)
    clock = pygame.time.Clock()
#Codigo de la clase del juegador o lo que compone a todo el jugador(movimiento,imagen, efectos de sonido.)
#----Funcion para dibujar un texto e pantalla.
    def draw_text(surface, text, size, x, y):
        fuente = pygame.font.SysFont("serif", size)
        text_surface = fuente.render(text, True, blanco)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x, y)
        surface.blit(text_surface, text_rect)

    class Jugador(pygame.sprite.Sprite):
        def __init__(self):
            super().__init__()
            self.images_right = []
            self.images_left = []
            self.index = 0
            self.counter = 0

        #Disparos
            self.cadencia = 450
            self.ultimo_disparo = pygame.time.get_ticks()
    
            for num in range(1, 4):
                img_right = pygame.image.load(f'run{num}.png')
                img_left = pygame.transform.flip(img_right, True, False)
                self.images_right.append(img_right)
                self.images_left.append(img_left)
        
            self.image = self.images_right[self.index]
            self.rect = self.image.get_rect()
            self.rect.x = ancho // 2
            self.rect.y = altura -35
            self.velocidad_y = 0
            self.jumped = False
            self.direction = 0

        #Vida
            self.hp = 100
            self.vidas = 3
            self.progreso = 0
    #Parte del codigo que indica el movimiento del personaje.(Velocidad, limites.)
        def update(self):
            dx = 0
            dy = 0
            walk_cooldown = 5
            self.speed_x = 0
            self.speed_y = 0

            key = pygame.key.get_pressed()
            '''if key[pygame.K_LEFT]:
                dx -= 5
                self.counter += 1
                self.direction = -1
                #jugador.animate2()
            if key[pygame.K_RIGHT]:
                dx += 5
                self.counter += 1
                self.direction = 1
            #  jugador.animate()
            if key[pygame.K_LEFT] == False and key[pygame.K_RIGHT] == False:
                self.counter = 0
                self.index = 0
                if self.direction == 1:
                    self.image = self.images_right[self.index]
                if self.direction == -1:
                    self.image = self.images_left[self.index]
            '''
            if key[pygame.K_UP]:
                dy -= 5
                self.counter += 1
                self.direction = 1
            if key[pygame.K_DOWN]:
                dy += 5
                self.counter += 1
                self.direction = 1    
            if self.counter > walk_cooldown:
                self.counter = 0
                self.index += 0
                if self.index >= len(self.images_right):
                    self.index = 0
                if self.direction == 1:
                    self.image = self.images_right[self.index]
                if self.direction == -1:
                    self.image = self.images_left[self.index]

                if key[pygame.K_SPACE]:
                    ahora = pygame.time.get_ticks()
                    if ahora - self.ultimo_disparo > self.cadencia:
                        self.disparo()
                        disparo.play()
                        self.ultimo_disparo = ahora
            
        #Limitando el borde derecho.
            if self.rect.right > 100:
                self.rect.right = 100
        #limitando el borde izquierdo.
            if self.rect.left < 0:
                self.rect.left = 0
        #Limitando el borde superior
            if self.rect.top < 0:
                self.rect.top = 0
        #Limitando el borde inferior.
            if self.rect.bottom > 600:
                self.rect.bottom = 600
            self.rect.x += dx
            self.rect.y += dy
    
        def disparo(self):
            bala = Disparos(self.rect.centerx, self.rect.top + 50)
            balas.add(bala)
        
    class Disparos(pygame.sprite.Sprite):
        def __init__(self,x,y):
            super().__init__()
            self.image = pygame.transform.scale(pygame.image.load("Disparo2.png").convert_alpha(),(25,10))
            self.image.set_colorkey(negro)
            self.rect = self.image.get_rect()
            self.radius = 13
            self.rect.bottom = y
            self.rect.centerx = x

        def update(self):
            self.rect.x += 25
            if self.rect.bottom < 0:
                self.kill

    class Perros(pygame.sprite.Sprite):
        def __init__(self):
            super().__init__()
            self.image = pygame.image.load("EnemigoV.png").convert()
            self.image.set_colorkey(negro)
            self.rect = self.image.get_rect()
            self.radius = 27
            self.rect.x = random.randrange(600,800)
            self.rect.y = random.randrange(altura - self.rect.height)
            self.speedx = random.randrange(-4,-2) #mueve a la derecha

        def update(self):
        #self.rect.y += self.speedy
            self.rect.x += self.speedx
        #Si el perro sale de los bordes lo vuelve a posicionar arriba.
            if self.rect.left < 180:
                self.rect.x = random.randrange(800,850)
                self.rect.y = random.randrange(altura - self.rect.height)
                jugador.hp -=7
                Golpe.play()

#---Barra de vida---
    def barra_hp(pantalla, x, y, hp):
        verde = (0,255,100)
        largo= 200
        ancho = 25
        calculo = int(jugador.hp / 100 * largo)
        borde = pygame.Rect(30, y, largo, ancho)
        rectangulo = pygame.Rect(30, 14, calculo, 18)
        pygame.draw.rect(pantalla, negro, borde, 3)
        pygame.draw.rect(pantalla, verde, rectangulo)
        Cora = pygame.image.load("corazon.png").convert()
        Cora.set_colorkey(negro)
        pantalla.blit(pygame.transform.scale(Cora, (50, 50)), (0, -5))
        Coragris = pygame.image.load("corawarning.png").convert()
        Coragris.set_colorkey(negro)

        if jugador.hp < 0:
            jugador.hp = 0
        if jugador.hp < 30:
            pantalla.blit(pygame.transform.scale(Coragris, (50, 50)), (0, -5))

    def barra_progreso(pantalla,x,y, progreso):
    #amarillo = (255,255,0)
    #largo= 200
    #ancho = 25
    #calculo = int(jugador.progreso / 100 * largo)
    #borde = pygame.Rect(600, 5, largo, ancho)
    #rectangulo = pygame.Rect(601, 8, calculo, 18)
    #pygame.draw.rect(pantalla, negro, borde, 3)
    #pygame.draw.rect(pantalla, amarillo, rectangulo)
        '''sol_img = pygame.image.load("EnemigoL.png").convert()
        sol_img.set_colorkey(negro)
        pantalla.blit(pygame.transform.scale(sol_img, (60, 60)), (580, 40))'''
    
    def game_over():
    #Texto a mostrar.
        game_over_texto = Fuente.render("Level number 3 not complete", True, (250,250,250))
        tiempo_texto = Fuente.render("Time realized: "+str(Tiempo),True,(255,255,255))
        marcador_texto = Fuente.render("Enemies defeated: "+str(marcador),True,(255,255,255))
        perdio_texto = Fuente.render("Better luck next time :l",True, (250,250,250))
    #Dibujar elementos
        fondo_GO = pygame.image.load("FondoGameOver.png").convert()
        pantalla.blit(fondo_GO, [0,0])
        pantalla.blit(game_over_texto, (ancho/2 - (game_over_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 4)))
        pantalla.blit(tiempo_texto, (ancho/2 - (tiempo_texto.get_width()/2), (altura/2 - tiempo_texto.get_height() * 2)))
        pantalla.blit(marcador_texto, (ancho/2 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 3)))
        pantalla.blit(perdio_texto, (370 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 1)))
    
    
        for jugador in all_sprites:
            jugador.kill

        pygame.display.update()
        time.sleep(5)
        pygame.quit()
        sys.exit()

    def game_win():
    #Texto a mostrar.
        game_over_texto = Fuente.render("You do a great job completing the last level congratulations", True, (250,250,250))
        tiempo_texto = Fuente.render("Time realized: "+str(Tiempo),True,(255,255,255))
        marcador_texto = Fuente.render("Enemys defeated: "+str(marcador),True,(255,255,255))
    #Dibujar elementos
        pantalla.blit(fondo, [0,0])
        pantalla.blit(game_over_texto, (ancho/2 - (game_over_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 4)))
        pantalla.blit(tiempo_texto, (ancho/2 - (tiempo_texto.get_width()/2), (altura/2 - tiempo_texto.get_height() * 2)))
        pantalla.blit(marcador_texto, (ancho/2 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 3)))
    
        for jugador in all_sprites:
            jugador.kill

        pygame.display.update()
        time.sleep(5)
        pygame.quit()
        sys.exit()

    Tiempo = pygame.time.get_ticks()//1000 
    fondo = pygame.image.load("Fondo3.png").convert()
#---Sprites---
    all_sprites = pygame.sprite.Group()
    perros_list = pygame.sprite.Group()
    perros_lis = Perros()
    all_sprites.add(perros_list)
    frontera = pygame.sprite.Group
    perros2_list = pygame.sprite.Group()
    balas = pygame.sprite.Group() 
    jugador = Jugador()
    all_sprites.add(jugador)

    for i in range(4):
        perros = Perros()
        all_sprites.add(perros)
        perros_list.add(perros)

#----Timer----
    Fuente = pygame.font.SysFont("serif",30)
    aux=1
    marcador=0
    bucle = True #Bucle principal del juego.
    while bucle:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                bucle = False
        
        Tiempo = pygame.time.get_ticks()//1000 
        if aux == Tiempo:
            aux+=1
            print(Tiempo)
        all_sprites.update()
        balas.update()
    #------Coliciones-----
    #Si se detecta colision entre el enemigo y el personaje se resta vida al parsonaje.
        colision = pygame.sprite.groupcollide(perros_list, balas, True, True, pygame.sprite.collide_circle)
        if colision:
            EnemieDie.play()
            perros_lis.kill()
            perros = Perros()
            all_sprites.add(perros)
            perros_list.add(perros)
            jugador.hp += 1
            marcador +=1
    #---Condicionales de ganar o perder.
        if jugador.hp <= 0:
            game_over()
    #if marcador == 15:
        #game_win()
        if Tiempo == 30:
            game_win()
    
        pantalla.blit(fondo, [0, 0])
        all_sprites.draw(pantalla)
    #Marcador
        draw_text(pantalla,"Enemies defeated: "+str(marcador), 30, 630, 10)
    #----Timer---
    #Funcion pra mostrar el timer en pantlla.
        timer = Fuente.render("Time: "+str(Tiempo),0,(255,255,255))
        barra_hp(pantalla, 600, 10, jugador.hp)
        barra_progreso(pantalla,100,10,jugador.progreso)
        balas.draw(pantalla)
        perros_list.draw(pantalla)
        pantalla.blit(timer,(40,35))
    
        pygame.display.flip()

    pygame.quit()
