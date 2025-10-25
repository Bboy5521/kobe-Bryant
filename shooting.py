import pgzrun,random
WIDTH,HEIGHT=600,700
TITLE="rip kobe bean Bryant"
kobe=Actor("kobe.png")
kobe.pos=random.randint(50,550),random.randint(50,670)
def draw():
    kobe.draw()
pgzrun.go()