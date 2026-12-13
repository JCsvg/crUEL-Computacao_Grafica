# Simulador do Sistema Solar (Gilberto)

Projeto de Computação Gráfica da UEL. A simulação permite observar os planetas de diferentes ângulos, aproximar a câmera e acompanhar as órbitas. Pressione Enter para começar e Esc para consultar os controles.

![Sol e planetas com as órbitas visíveis](imagens/readme/solar-sistema.webp)

| Tela inicial | Controles da simulação |
| :---: | :---: |
| ![Tela inicial](imagens/readme/solar-inicio.webp) | ![Controles da simulação](imagens/readme/solar-controles.webp) |

## Ferramentas usadas

| Ferramenta | Uso no projeto |
| --- | --- |
| Python e Pygame | Janela, tela inicial e comandos de teclado e mouse. |
| PyOpenGL e GLU | Câmera, iluminação e renderização dos planetas em 3D. |
| `math` do Python | Cálculo da posição da câmera a partir dos ângulos de rotação. |

## Executar a simulação

Use Python 3.10 ou superior e um ambiente gráfico com OpenGL e GLU. No Linux ou macOS, execute na raiz do projeto.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## Controles

| Tecla | Ação |
| --- | --- |
| Enter ou clique no botão inicial | Iniciar a simulação |
| Z / X | Aproximar ou afastar a câmera |
| W, A, S, D | Girar a câmera em torno do foco |
| Setas | Mover o ponto de foco |
| C | Acelerar o tempo enquanto a tecla estiver pressionada |
| F | Pausar ou continuar |
| Insert | Exibir ou ocultar órbitas |
| Esc | Abrir ou fechar os controles |

## Estrutura do projeto

- `src/app/planetario.py`: Lógica principal da simulação 3D e renderização.
- `src/app/game.py`: Gerenciamento da janela Pygame e loop principal.
- `src/formas/primitivas.py`: Funções auxiliares para desenho 3D (esferas, anéis).
- `src/assets/textures/`: Imagens usadas para texturizar os planetas.
- `main.py`: Arquivo de entrada.
