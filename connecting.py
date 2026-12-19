import pgzrun,random,time,pyautogui

WIDTH,HEIGHT=pyautogui.size()

points = [
    (200, 150),
    (325, 300),
    (450, 100),
    (575, 300),
    (700, 150),
    (650, 500),
    (250, 500),
    (180, 150)
]

Crowns=[]
for i in points:
    A=Actor("tiny_crown")
    A.pos=i
    Crowns.append(A)

crown=Actor("big_crown")
crown.pos=700,300
def draw():
    for i,v in enumerate(Crowns):
        print(i,v)

        v.draw()
        screen.draw.text(str(i+1),(v.pos[0],v.pos[1]+20))


def on_mouse_down(pos):
    pass

pgzrun.go()
