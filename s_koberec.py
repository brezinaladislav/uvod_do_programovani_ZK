import turtle

class koberec:
    def __init__(self, strana, stupen):
        self.strana = strana
        self.stupen = stupen
        self.okno = turtle.Screen()
        self.zelva = turtle.Turtle()
        self.zelva.hideturtle()
        self.zelva.speed(0)
        self.okno.tracer(0)

    def ctverec(self, x, y, velikost):
        self.zelva.penup()
        self.zelva.goto(x, y)
        self.zelva.setheading(0)
        self.zelva.pendown()
        self.zelva.begin_fill()
        for _ in range(4):
            self.zelva.forward(velikost)
            self.zelva.left(90)
        self.zelva.end_fill()

    def vykresleni(self, x, y, velikost, hloubka):
        if hloubka == 0:
            self.ctverec(x, y, velikost)
            return
        nova_velikost = velikost / 3
        for radek in range(3):
            for sloupec in range(3):
                if not (radek == 1 and sloupec == 1):
                    self.vykresleni(x + sloupec * nova_velikost, y + radek * nova_velikost, nova_velikost, hloubka - 1)

    def run(self):
        self.vykresleni(-self.strana/2, -self.strana/2, self.strana, self.stupen)
        self.okno.update()
        print("Vykreslení proběhlo v pořádku.")
        self.okno.mainloop()

try:
    strana = float(input("Zadejte délku strany čtverce (např. 300): "))
    stupen = int(input("Zadejte stupeň vykreslení (max = 5): "))
    if 0 <= stupen <= 5:
        koberec(strana, stupen).run()
    else:
        print("Stupeň musí být celé číslo od 0 do 5.")
except ValueError:
    print("Neplatný vstup, zadejte číslo.")