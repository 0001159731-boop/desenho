import turtle as t

t.speed(100)

# Desenhar triângulo azul
t.color('blue')
for _ in range(3):
    t.forward(100)
    t.left(120)

# Posicionar para desenhar quadrado amarelo
t.penup()
t.goto(100, -40)
t.pendown()

# Desenhar quadrado amarelo
t.color('yellow')
for _ in range(4):
    t.forward(90)
    t.left(90)

# Posicionar para desenhar círculo roxo
t.penup()
t.goto(0, 200)
t.pendown()

# Desenhar círculo roxo (aproximado)
t.color('purple')
t.circle(50)

# Posicionar para desenhar hexágono vermelho
t.penup()
t.goto(50, -200)
t.pendown()

# Desenhar hexágono vermelho

t.color('red')
for _ in range(6):
    t.forward(100)
    t.left(60)
