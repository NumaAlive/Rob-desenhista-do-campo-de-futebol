import turtle
import math

# =========================
# CONFIGURAÇÕES
# =========================

tela = turtle.Screen()
tela.title("Campo de Futebol")
tela.setup(width=1100, height=750)

robo = turtle.Turtle()
robo.speed(5)

# AUMENTE ESTE NÚMERO PARA AUMENTAR O CAMPO
ESCALA = 8


# =========================
# FUNÇÕES AUXILIARES
# =========================

def pos(x, y):
    return x * ESCALA, y * ESCALA


def caneta_baixar():
    robo.pendown()


def caneta_levantar():
    robo.penup()


# =========================
# DESENHO DO CAMPO
# =========================

def desenhar_contorno():

    robo.penup()
    robo.goto(*pos(-52.5, 34))

    robo.pendown()

    robo.goto(*pos(52.5, 34))
    robo.goto(*pos(52.5, -34))
    robo.goto(*pos(-52.5, -34))
    robo.goto(*pos(-52.5, 34))

    robo.penup()


def desenhar_linha_do_meio():

    robo.penup()
    robo.goto(*pos(0, 34))

    robo.pendown()
    robo.goto(*pos(0, -34))

    robo.penup()


def desenhar_grande_area_direita():

    robo.penup()
    robo.goto(*pos(52.5, 20.16))

    robo.pendown()

    robo.goto(*pos(36, 20.16))
    robo.goto(*pos(36, -20.16))
    robo.goto(*pos(52.5, -20.16))
    robo.goto(*pos(52.5, 20.16))

    robo.penup()


def desenhar_grande_area_esquerda():

    robo.penup()
    robo.goto(*pos(-52.5, 20.16))

    robo.pendown()

    robo.goto(*pos(-36, 20.16))
    robo.goto(*pos(-36, -20.16))
    robo.goto(*pos(-52.5, -20.16))
    robo.goto(*pos(-52.5, 20.16))

    robo.penup()


def desenhar_circulo_central():

    robo.penup()

    # Começa na parte inferior do círculo
    robo.goto(*pos(0, -9.15))

    robo.setheading(0)

    robo.pendown()

    robo.circle(9.15 * ESCALA)

    robo.penup()


# =========================
# PONTOS
# =========================

def desenhar_ponto_central():

    robo.penup()

    robo.goto(*pos(0, -0.5))

    robo.setheading(0)

    robo.pendown()

    robo.begin_fill()
    robo.circle(0.5 * ESCALA)
    robo.end_fill()

    robo.penup()


def desenhar_ponto_penalti_esquerdo():

    robo.penup()

    robo.goto(*pos(-43.5, -0.5))

    robo.setheading(0)

    robo.pendown()

    robo.begin_fill()
    robo.circle(0.5 * ESCALA)
    robo.end_fill()

    robo.penup()


def desenhar_ponto_penalti_direito():

    robo.penup()

    robo.goto(*pos(43.5, -0.5))

    robo.setheading(0)

    robo.pendown()

    robo.begin_fill()
    robo.circle(0.5 * ESCALA)
    robo.end_fill()

    robo.penup()


# =========================
# MEIA-LUA ESQUERDA
# =========================

def desenhar_meia_lua_esquerda():

    centro_x = -43.5
    centro_y = 0
    raio = 18

    robo.penup()

    angulo_inicial = math.degrees(
        math.acos(((-36) - centro_x) / raio)
    )

    x = centro_x + raio * math.cos(
        math.radians(angulo_inicial)
    )

    y = centro_y + raio * math.sin(
        math.radians(angulo_inicial)
    )

    robo.goto(*pos(x, y))

    robo.pendown()

    for i in range(101):

        angulo = angulo_inicial - (
            2 * angulo_inicial * i / 100
        )

        x = centro_x + raio * math.cos(
            math.radians(angulo)
        )

        y = centro_y + raio * math.sin(
            math.radians(angulo)
        )

        robo.goto(*pos(x, y))

    robo.penup()


# =========================
# MEIA-LUA DIREITA
# =========================

def desenhar_meia_lua_direita():

    centro_x = 43.5
    centro_y = 0
    raio = 18

    robo.penup()

    angulo_inicial = math.degrees(
        math.acos((centro_x - 36) / raio)
    )

    x = centro_x - raio * math.cos(
        math.radians(angulo_inicial)
    )

    y = centro_y + raio * math.sin(
        math.radians(angulo_inicial)
    )

    robo.goto(*pos(x, y))

    robo.pendown()

    for i in range(101):

        angulo = angulo_inicial - (
            2 * angulo_inicial * i / 100
        )

        x = centro_x - raio * math.cos(
            math.radians(angulo)
        )

        y = centro_y + raio * math.sin(
            math.radians(angulo)
        )

        robo.goto(*pos(x, y))

    robo.penup()


# =========================
# EXECUÇÃO
# =========================

desenhar_contorno()
desenhar_linha_do_meio()

desenhar_circulo_central()

desenhar_grande_area_esquerda()
desenhar_grande_area_direita()

desenhar_ponto_central()

desenhar_ponto_penalti_esquerdo()
desenhar_ponto_penalti_direito()

desenhar_meia_lua_esquerda()
desenhar_meia_lua_direita()

robo.hideturtle()

tela.mainloop()