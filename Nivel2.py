import pygame, random, sys, time
def nivel2():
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
    sol = pygame.mixer.Sound("PanelP.wav") #Se declara para despues ponerla en la funcion de saltar.
    pygame.mixer.Sound.set_volume(sol,0.2)
    hurt = pygame.mixer.Sound("Hit.wav")
    pygame.mixer.Sound.set_volume(hurt,0.5)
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
            if key[pygame.K_LEFT]:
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
         
            if key[pygame.K_UP]:
                dy -= 5
                self.counter += 1
            #self.direction = -1
            if key[pygame.K_DOWN]:
                dy += 5
                self.counter += 1
            #self.direction = 1
                
            if self.counter > walk_cooldown:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images_right):
                    self.index = 0
                if self.direction == 1:
                    self.image = self.images_right[self.index]
                if self.direction == -1:
                    self.image = self.images_left[self.index]
            
        #Limitando el borde derecho.
            if self.rect.right > ancho:
                self.rect.right = ancho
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

    class Perros(pygame.sprite.Sprite):
        def __init__(self):
            super().__init__()
            self.image = pygame.image.load("Enemigo.png").convert()
            self.image.set_colorkey(negro)
            self.rect = self.image.get_rect()
        ###self.rect.x = random.randrange(ancho - self.rect.width)
            self.rect.y = random.randrange(-100, 600)
        #self.speedy = random.randrange(2,7)
            self.speedx = random.randrange(2,5) #mueve a la derecha

        def update(self):
        #self.rect.y += self.speedy
            self.rect.x += self.speedx
        #Si el perro sale de los bordes lo vuelve a posicionar arriba.
        #if self.rect.top > altura + 10 or self.rect.left < -25 or self.rect.right > ancho + 25:
            if self.rect.left < -25:
                self.rect.y = random.randrange(altura - self.rect.width)
                self.speedx = random.randrange(-0,5)
            elif self.rect.right > ancho + 25:
                self.rect.y = random.randrange(altura - self.rect.width)
                self.speedx = random.randrange(-5,0)

    class Panel(pygame.sprite.Sprite):
        def __init__(self):
            super().__init__()
            panel_image = pygame.image.load("panel.png").convert()
            self.image = pygame.transform.scale(panel_image, (50, 50))
            self.image.set_colorkey(blanco)
        #self.image.set_colorkey(negro)
            self.rect = self.image.get_rect()
            self.rect.x = random.randrange(ancho - self.rect.width)
            self.rect.y = random.randrange(altura - self.rect.height)

#---Barra de vida o funcion de vidas---
    def barra_hp(pantalla, x, y, hp):
        verde = (0,255,100)
        largo= 200
        ancho = 25
        calculo = int(jugador.hp / 100 * largo)
        borde = pygame.Rect(45, y, largo, ancho)
        rectangulo = pygame.Rect(45, 14, calculo, 18)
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
        amarillo = (255,255,0)

        largo= 200
        ancho = 25
        calculo = int(jugador.progreso / 100 * largo)
        borde = pygame.Rect(600, 5, largo, ancho)
        rectangulo = pygame.Rect(601, 8, calculo, 18)
        pygame.draw.rect(pantalla, negro, borde, 3)
        pygame.draw.rect(pantalla, amarillo, rectangulo)
        if calculo >= 0 and calculo < 50:
            sol_barra = pygame.image.load("panel.png").convert()
            sol_barra.set_colorkey(blanco)
            pantalla.blit(pygame.transform.scale(sol_barra, (40, 40)), (560, 0))
        elif calculo >= 50 and calculo < 180:
            sol_barra = pygame.image.load("PataDePanel.png").convert()
            sol_barra.set_colorkey(negro)
            pantalla.blit(pygame.transform.scale(sol_barra, (50, 50)), (550, -10))
        elif calculo >= 180 and calculo < 200:
            sol_barra = pygame.image.load("PanelCompleto.png").convert()
            sol_barra.set_colorkey(negro)
            pantalla.blit(pygame.transform.scale(sol_barra, (70, 70)), (545, -15)) 

    def game_over():
    #Texto a mostrar.
        game_over_texto = Fuente.render("Unlucky level 2 not finished correctly", True, (250,250,250))
        marcador_texto = Fuente.render("Panels collected: "+str(marcador),True,(255,255,255))
        perdio_texto = Fuente.render("Don't worry u have more chances ; D",True, (250,250,250))
    #Dibujar elementos
        fondo_GO = pygame.image.load("FondoGameOver.png").convert()
        pantalla.blit(fondo_GO, [0,0])
        pantalla.blit(game_over_texto, (ancho/2 - (game_over_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 4)))
        pantalla.blit(marcador_texto, (ancho/2 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 2.5)))
        pantalla.blit(perdio_texto, (290 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 1)))
    
        for jugador in all_sprites:
            jugador.kill

        pygame.display.update()
        time.sleep(5)
        pygame.quit()
        sys.exit()

    def game_win():
    #Texto a mostrar.
        game_over_texto = Fuente.render("Great!, u complete the level 2 ", True, (0,0,0))
        marcador_texto = Fuente.render("Panels collected: "+str(marcador),True,(0,0,0))
        gano_texto = Fuente.render("Great work continue to the next level",True, (0,0,0))
    #Dibujar elementos
        fondo_win2 = pygame.image.load("FondoWin2.png").convert()
        pantalla.blit(fondo_win2, [0,0])
        pantalla.blit(game_over_texto, (ancho/2 - (game_over_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 4)))
        pantalla.blit(marcador_texto, (ancho/2 - (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 2.5)))
        pantalla.blit(gano_texto, (290- (marcador_texto.get_width()/2), (altura/2 - marcador_texto.get_height() * 1)))
    
        for jugador in all_sprites:
            jugador.kill

        pygame.display.update()
        time.sleep(5)
        pygame.quit()
        sys.exit()

    fondo = pygame.image.load("Fondo2.png").convert()
#---Sprites---
    all_sprites = pygame.sprite.Group()
    sol_list = pygame.sprite.Group()
    perros_list = pygame.sprite.Group()
    panel_list = pygame.sprite.Group()
    panel = Panel() #Error de un sprite sin poder tocarlo.
    jugador = Jugador()
    all_sprites.add(jugador)
#all_sprites.add(panel)

#bucle for loop para crear tantos soles como le pidamos.
    for i in range(1):
        panel = Panel()
        all_sprites.add(panel)
        panel_list.add(panel)
    for i in range(7):
        perros = Perros()
        all_sprites.add(perros)
        perros_list.add(perros)

#---Game Over---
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
    #------Coliciones-----
        catch = pygame.sprite.spritecollide(jugador, panel_list, True)
        for hit in catch:
            sol.play()
            paneles = Panel()
            all_sprites.add(paneles)
            panel_list.add(paneles)
        if catch:
            marcador +=1
            jugador.progreso += 6.66

        golpe = pygame.sprite.spritecollide(jugador, perros_list, True)
        if golpe:
            hurt.play()
            perros = Perros()
            all_sprites.add(perros)
            perros_list.add(perros)
        #marcador -=1
            jugador.hp -= 17
        if jugador.hp <= 0:
            game_over()
        if marcador == 15:
            game_win()
        if Tiempo == 50:
            game_over()

        pantalla.blit(fondo, [0, 0])
        all_sprites.draw(pantalla)
    #Marcador
        draw_text(pantalla,""+str(marcador), 30, 548, 3.5)
    #----Timer---
    #Funcion pra mostrar el timer en pantlla.
        timer = Fuente.render("Time: "+str(Tiempo),0,(255,255,255))
        barra_hp(pantalla, 600, 10, jugador.hp)
        barra_progreso(pantalla,100,10,jugador.progreso)
        pantalla.blit(timer,(40,40))
    
        pygame.display.flip()

    pygame.quit()
