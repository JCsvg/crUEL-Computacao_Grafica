import random

import pygame
from OpenGL.GL import *
from OpenGL.GLU import gluOrtho2D

from src.formas.primitivas import desenhar_esfera


class Inicio:
    def __init__(self):
        self.textura = glGenTextures(1)
        self.layout = None
        self.rotacao = 0.0

    @staticmethod
    def botao(w, h):
        escala = min(w / 1200, h / 800)
        return pygame.Rect(w * .08, h * .66, 326 * escala, 68 * escala)

    def _painel(self, w, h, destaque):
        escala = min(w / 1200, h / 800)
        tela = pygame.Surface((w, h), pygame.SRCALPHA)
        rng = random.Random(7)
        for _ in range(w * h // 900):
            x, y = rng.randrange(w), rng.randrange(h)
            brilho = rng.randint(45, 180)
            pygame.draw.circle(tela, (brilho, brilho, 220, brilho), (x, y), 1)

        def texto(s, x, y, tamanho, cor, forte=False):
            fonte = pygame.font.SysFont("DejaVu Sans", max(1, round(tamanho * escala)), bold=forte)
            tela.blit(fonte.render(s, True, cor), (x, y))

        x = int(w * .08)
        azul = "#81e2ff"
        branco = "#f4f7ff"
        texto("S I M U L A D O R   3 D", x, h * .22, 17, azul, True)
        texto("Sistema", x - 5 * escala, h * .29, 89, branco, True)
        texto("Solar", x - 5 * escala, h * .42, 89, branco, True)
        botao = self.botao(w, h)
        pygame.draw.rect(tela, "#c7f5ff" if destaque else azul, botao, border_radius=round(14 * escala))
        texto("Iniciar simulação", x + 24 * escala, botao.y + 20 * escala, 21, "#071624", True)
        texto("ENTER", botao.right - 82 * escala, botao.y + 25 * escala, 14, "#154964", True)
        texto("ESC   Controles", x, botao.bottom + 22 * escala, 17, "#c1d4eb")
        glBindTexture(GL_TEXTURE_2D, self.textura)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, w, h, 0, GL_RGBA,
                     GL_UNSIGNED_BYTE, pygame.image.tobytes(tela, "RGBA", True))

    def desenhar(self, w, h, dt, terra):
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        glClearColor(.012, .029, .067, 1)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        gluOrtho2D(0, w, 0, h)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()
        glDisable(GL_DEPTH_TEST)
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glEnable(GL_TEXTURE_2D)
        destaque = self.botao(w, h).collidepoint(pygame.mouse.get_pos())
        if self.layout != (w, h, destaque):
            self._painel(w, h, destaque)
            self.layout = (w, h, destaque)
        glBindTexture(GL_TEXTURE_2D, self.textura)
        glColor3f(1, 1, 1)
        glBegin(GL_QUADS)
        for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
            glTexCoord2f(u, v)
            glVertex2f(u * w, v * h)
        glEnd()

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        glOrtho(0, w, 0, h, -w, w)
        glMatrixMode(GL_MODELVIEW)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glLightfv(GL_LIGHT0, GL_POSITION, (-1, .6, .45, 0))
        glLightfv(GL_LIGHT0, GL_AMBIENT, (.07, .09, .16, 1))
        glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.45, 1.5, 1.6, 1))
        glTranslatef(.804 * w, .5 * h, 0)
        glRotatef(-23.4, 0, 0, 1)
        glRotatef(-90, 1, 0, 0)
        self.rotacao = (self.rotacao + min(dt, 100) * .004) % 360
        glRotatef(28 + self.rotacao, 0, 0, 1)
        desenhar_esfera(min(w * .32, h * .46), terra, 128, 96)
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopAttrib()
