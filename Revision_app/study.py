import pygame
import gzip
import json
import os

pygame.init()

screen = pygame.display.set_mode((800,600))
screen.fill((255,255,255))

class Theme:
    white = (255,255,255)
    black = (0,0,0)
    BG_colour = white
    text_colour = black
    button_colour = (137,207,240)
    button_border_colour = (0,0,0)
    button_text_colour = (0,0,0)
    maintext = (0,0,0)


class text():
    def __init__(self,message, size, colour):
        self.message = message
        self.size = size
        self.colour = colour
    
    def draw(self,y,screen,centered = None, x = None,rect = None): #x and y doesnt have to be supplied
        font = pygame.font.SysFont("Trebuchet MS", int(self.size),bold=True)
        img = font.render(self.message,True,self.colour)
        if centered == True:
            text_rect = img.get_rect(center=(screen.get_width()//2 ,y))
            screen.blit(img,text_rect)
        
        elif rect != None:
            text_rect = img.get_rect(center=rect.center)
            screen.blit(img,text_rect)

        else:
            if type(x) != int and type(x) != float:
                screen.fill(Theme.BG_colour)
                error_msg = font.render("ERROR LOADING MESSAGE = COORD NOT INT",True,(255,0,0))
                text_rect = error_msg.get_rect(center =(screen.get_width()//2,y))
                screen.blit(error_msg,text_rect)
            else:
                screen.blit(img, (x,y))

class button():
    def __init__(self,name):
        self.name = name
    
    def draw(self, width, height,x,y):
        self.main = pygame.draw.rect(screen, Theme.button_colour, pygame.Rect(x-width//2,y,width,height),border_radius=20)
        self.border = pygame.draw.rect(screen, Theme.button_border_colour, pygame.Rect(x-width//2,y,width,height),2,20)
        text_size = max(12,height*0.4) 
        name = text(self.name,text_size,(Theme.button_text_colour))
        name.draw(y + height//2, screen, rect=self.main)
        

    def is_clicked(self, pos):
        if self.main.collidepoint(pos) or self.border.collidepoint(pos):
            return True
        return False
    
    def move_to(show_screen):
        show_screen()


def menu_screen(pos):
    global current_screen
    screen.fill(Theme.BG_colour)
    title = text("Study with me", 38,Theme.maintext)
    title.draw(100,screen,centered=True)
    start = button("Revise")
    start.draw(200,70,screen.get_width()//2,200)
    if pos != None:
        if start.is_clicked(pos):
            current_screen = "subject_choice_screen"
        


def subject_choice_screen(pos):
    global current_screen
    screen.fill(Theme.BG_colour)
    x_start = 100
    y_start = 200
    x = x_start
    y = y_start
    screen_title = text("Subjects",38,Theme.maintext)
    screen_title.draw(100,screen,centered=True)
    for subject in subjects:
        subject_button = button(subject)
        subject_button.draw(150, 70,x,y)
        x+=200
        if x > screen.get_width():
            x = x_start
            y += 120
        if pos != None:
            if subject_button.is_clicked(pos):
                current_screen = subject_button.name
                

def subject_screen(subject,pos):
    global current_screen
    subject = subject
    screen.fill(Theme.BG_colour)
    screen_title = text(subject,38,Theme.maintext)
    screen_title.draw(100, screen, centered=True)
    methods = ["Notes","Flashcards","Question Bank"]
    x_start = 100
    y_start = 200
    x = x_start
    y = y_start
    for method in methods:
        method_button = button(method)
        method_button.draw(200,70,x,y)
        y+=120
        if y > screen.get_height():
            y = y_start
            x +=200
        if pos != None:
            if method_button.is_clicked(pos):
                current_screen = method
                return subject

def load_subject_notes(subject):
    path = "notes/"+subject.lower() + ".json.gz"
    try:
        with gzip.open(path,"rt",encoding="utf-8") as f:
            subject_notes = f.read()
            return subject_notes

    except:
        screen.fill(Theme.BG_colour)
        error_msg = text("Error Loading Notes:Notes Not Found",38,(255,0,0))
        error_msg.draw(screen.get_height()//2,screen,centered=True)


def notes(pos):
    global current_screen
    screen.fill(Theme.BG_colour)
    screen_title = text("Notes",38,Theme.maintext)
    create_notes = button("Create")
    study_notes = button("Study")
    screen_title.draw(100,screen,centered=True)
    create_notes.draw(200,70,screen.get_width()//2-120,200)
    study_notes.draw(200,70,screen.get_width()//2+120,200)
    if pos != None:
        if create_notes.is_clicked(pos):
            current_screen = "create_notes"
        elif study_notes.is_clicked:
            current_screen = "study_notes"
             

def flashcards(subject,pos):
    return 
def questionbank(subject,pos):
    return
def study_notes(subject,pos):
    screen.fill(Theme.BG_colour)
    screen_title = text("Study",38,Theme.maintext)
    screen_title.draw(100,screen,centered=True)
    notes=load_subject_notes(subject)
    


def create_notes(subject,pos):
    
    return

subjects = ["Computing","Maths","Physics","Biology","Chemistry","Sociology","Politics","History"]
methods = ["Notes","Flashcards","Questionbank","study_notes","create_notes"]

current_screen = "menu_screen"
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
        else:
            pos = None
        if current_screen in subjects:
            subject = subject_screen(current_screen,pos)

        elif current_screen in methods:
            if current_screen == "Notes":
                notes(pos)
            elif current_screen == "Flashcards":
                flashcards(subject,pos)

            elif current_screen == "Questionbank":
                questionbank(subject,pos)

            elif current_screen == "study_notes":
                study_notes(subject,pos)

            elif current_screen == "create_notes":
                create_notes(subject,pos)

        else:
            globals()[current_screen](pos)
    
    pygame.display.update()
    pygame.display.flip()            

    

                
            
pygame.quit()