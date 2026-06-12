import pygame 
#Clase de los botoens
class Button():
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int (width*scale),int(height*scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False

    def draw (self,surface):
        action = False
        #Posicionamiento del mouse
        pos = pygame.mouse.get_pos()

        #Verificación del mouse sobrepuesto y condiciones de clicks
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0]== 1 and self.clicked == False:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        
        #Dibuja el botón en la pantalla
        surface.blit(self.image,(self.rect.x,self.rect.y))

        return action
