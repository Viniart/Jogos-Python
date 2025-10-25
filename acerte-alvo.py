# Baixar o Pygame e Importar o Pygame
import pygame
import random

# Inicia o Pygame
pygame.init()

# Variaveis Relevantes para o Jogo
ALTURA_TELA = 600
LARGURA_TELA = 800

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption('Acerte o Alvo!')

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)

relogio = pygame.time.Clock()
rodando = True

# Largura e altura do alvo
TAMANHO_ALVO = 50

#                  Onde ele vai estar, x, y
alvo_rect = pygame.Rect(375, 275, TAMANHO_ALVO, TAMANHO_ALVO)

pontuacao = 0
fonte = pygame.font.SysFont("bahnschrift", 35)

while rodando:

    # 1. Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if alvo_rect.collidepoint(evento.pos):
                alvo_rect.x = random.randrange(0, LARGURA_TELA - TAMANHO_ALVO)
                alvo_rect.y = random.randrange(0, ALTURA_TELA - TAMANHO_ALVO)
                pontuacao += 1 


    tela.fill(PRETO)

    pygame.draw.rect(tela, VERMELHO, alvo_rect)

    texto_pontos = fonte.render(f"Pontos: {pontuacao}", True, BRANCO)

    tela.blit(texto_pontos, (10, 10))

    pygame.display.flip()

    relogio.tick(60)

pygame.quit()