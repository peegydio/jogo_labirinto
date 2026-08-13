import pygame
import sys
import cores

def desenhar_labirinto(tela, labirinto, tamanho_bloco):
    for i in range(len(labirinto)):
        for j in range(len(labirinto[i])):
            if labirinto[i][j]:
                rect = pygame.Rect(j * tamanho_bloco, i * tamanho_bloco, tamanho_bloco, tamanho_bloco)
                pygame.draw.rect(tela, cores.azul_neon, rect)

def main():
    pygame.init()

    tamanho_bloco = 40  # Tamanho de cada "casa" do labirinto (40x40)

    labirinto = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]

    largura_tela = len(labirinto[0]) * tamanho_bloco
    altura_tela = len(labirinto) * tamanho_bloco

    tela = pygame.display.set_mode((largura_tela, altura_tela))
    pygame.display.set_caption("Labirinto do Perseguidor")


    #Loop Principal
    relogio = pygame.time.Clock()

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        tela.fill(cores.preto)
        desenhar_labirinto(tela, labirinto, tamanho_bloco)
        pygame.display.flip()
        relogio.tick(60)


if __name__ == "__main__":
    main()
