import pgzrun
import random

WIDTH = 700
HEIGHT = 420

number_of_dots = 10
store_of_dots = []
next_dot = 0 

lines = []

def create_dot():
    for i in range(number_of_dots):    
        dot = Actor("dot")
        dot.pos = (random.randint(50,WIDTH - 50),random.randint(50,HEIGHT - 25))
        store_of_dots.append(dot) 

def draw():
    screen.fill("black")
    number = 1
    for dot in store_of_dots:
        dot.draw() 
        screen.draw.text(str(number),(dot.pos[0],dot.pos[1]+25))
        number = number + 1
    for i in lines:
        screen.draw.line(i[0],i[1],(255,255,255))

create_dot()

def on_mouse_down(pos):
    global lines , next_dot
    if next_dot < number_of_dots:
        if store_of_dots[next_dot].collidepoint(pos):
            if next_dot:
                lines.append((store_of_dots[next_dot - 1].pos,store_of_dots[next_dot].pos))
            next_dot += 1
        else:
            next_dot = 0 
            lines = []


pgzrun.go()