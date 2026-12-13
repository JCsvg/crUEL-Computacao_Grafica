# src/app/game.py
# Este arquivo contém a lógica principal da janela e o loop do jogo usando Pygame.
# Ele serve como a "ponte" entre o sistema operacional (janela/eventos) e o Planetário (renderização).

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importa configurações globais e a classe principal da simulação
from src.config import LARGURA_TELA, ALTURA_TELA, TITULO_JANELA, FPS
from src.app.planetario import Planetario
from src.app.inicio import Inicio

class Jogo:
    """
    Gerencia a janela principal, contexto OpenGL e o loop de eventos (Game Loop).
    """
    def __init__(self):
        # Inicializa subsistemas do Pygame
        pygame.init()
        pygame.font.init() # Inicializa fontes

        # Cria a janela com suporte a OpenGL e redimensionamento
        pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA), DOUBLEBUF | OPENGL | RESIZABLE)
        pygame.display.set_caption(TITULO_JANELA)

        self.clock = pygame.time.Clock()
        self.planetario = Planetario()
        self.running = True

        # Estado da tela de ajuda
        self.inicio = Inicio()
        self.no_menu = True
        self.mostrar_ajuda = False
        self.textura_ajuda = self._criar_textura_ajuda()

    def _criar_textura_ajuda(self):
        """Gera uma textura OpenGL contendo o texto de instruções."""
        w, h = 670, 550
        surface = pygame.Surface((w, h), pygame.SRCALPHA)
        azul = "#81e2ff"
        pygame.draw.rect(surface, "#08182c", surface.get_rect(), border_radius=24)
        pygame.draw.rect(surface, "#28506a", surface.get_rect(), 2, border_radius=24)

        def texto(valor, pos, tamanho, cor, forte=False):
            fonte = pygame.font.SysFont("DejaVu Sans", tamanho, bold=forte)
            surface.blit(fonte.render(valor, True, cor), pos)

        texto("S I S T E M A   S O L A R", (38, 30), 14, azul, True)
        texto("Controles", (36, 56), 36, "#f4f7ff", True)
        linhas = [
            ("W A S D", "Girar a câmera"),
            ("Setas", "Mover o ponto de foco"),
            ("Z / X", "Aproximar ou afastar"),
            ("Insert", "Mostrar ou ocultar órbitas"),
            ("C", "Acelerar 5 vezes enquanto segura"),
            ("F", "Pausar ou continuar"),
            ("Esc", "Abrir ou fechar os controles"),
        ]
        for i, (tecla, acao) in enumerate(linhas):
            y = 124 + 57 * i
            caixa = pygame.Rect(38, y, 112, 40)
            pygame.draw.rect(surface, "#123653", caixa, border_radius=9)
            rotulo = pygame.font.SysFont("DejaVu Sans", 17, bold=True).render(tecla, True, azul)
            surface.blit(rotulo, rotulo.get_rect(center=caixa.center))
            texto(acao, (178, y + 7), 19, "#dfedfe")

        # Converte para textura OpenGL
        data = pygame.image.tostring(surface, "RGBA", 1)
        tex_id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, tex_id)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, w, h, 0, GL_RGBA, GL_UNSIGNED_BYTE, data)
        glBindTexture(GL_TEXTURE_2D, 0)

        return tex_id

    def _desenhar_ajuda(self, width, height):
        """Desenha o overlay de ajuda na tela."""
        if not self.textura_ajuda: return

        # Salva estados anteriores
        glPushAttrib(GL_ENABLE_BIT | GL_CURRENT_BIT)
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        gluOrtho2D(0, width, 0, height)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()

        glDisable(GL_DEPTH_TEST)
        glDisable(GL_LIGHTING)
        glEnable(GL_TEXTURE_2D)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        glDisable(GL_TEXTURE_2D)
        glColor4f(.012, .029, .067, .78)
        glRectf(0, 0, width, height)
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, self.textura_ajuda)
        glColor4f(1, 1, 1, 1)

        # Centraliza o quadro de ajuda
        escala = min(1, width / 710, height / 590)
        painel_w, painel_h = 670 * escala, 550 * escala
        x = (width - painel_w) / 2
        y = (height - painel_h) / 2

        glBegin(GL_QUADS)
        glTexCoord2f(0, 0); glVertex2f(x, y)
        glTexCoord2f(1, 0); glVertex2f(x + painel_w, y)
        glTexCoord2f(1, 1); glVertex2f(x + painel_w, y + painel_h)
        glTexCoord2f(0, 1); glVertex2f(x, y + painel_h)
        glEnd()

        # Restaura estados
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopAttrib()

    def evento(self, event):
        if event.type == pygame.QUIT:
            self.running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.mostrar_ajuda = not self.mostrar_ajuda
        elif self.mostrar_ajuda:
            return
        elif self.no_menu:
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.no_menu = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                tamanho = pygame.display.get_surface().get_size()
                if self.inicio.botao(*tamanho).collidepoint(event.pos):
                    self.no_menu = False
        else:
            self.planetario.processar_evento(event)

    def quadro(self, dt):
        w, h = pygame.display.get_surface().get_size()
        if not w or not h:
            return
        glViewport(0, 0, w, h)
        if self.no_menu:
            self.inicio.desenhar(w, h, dt, self.planetario.texture_ids["earth"])
        else:
            if not self.mostrar_ajuda:
                teclas = pygame.key.get_pressed()
                self.planetario.processar_input(teclas)
                self.planetario.atualizar(fator_velocidade=5.0 if teclas[pygame.K_c] else 1.0)
            self.planetario.config_camera_projecao(w, h)
            self.planetario.renderizar()
        if self.mostrar_ajuda:
            self._desenhar_ajuda(w, h)

    def executar(self):
        while self.running:
            dt = self.clock.tick(FPS)
            for event in pygame.event.get():
                self.evento(event)
            self.quadro(dt)
            pygame.display.flip()
        pygame.quit()
