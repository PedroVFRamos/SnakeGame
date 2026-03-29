import pygame
import random

pygame.init()

largura = 1080
altura = 720
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Snake Game")

preto = (0, 0, 0)
verde = (0, 255, 0)
vermelho = (255, 0, 0)
azul = (0, 0, 255)

tamanho_bloco = 25
velocidade = 12

clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 25)

def mensagem(msg, cor):
    texto = fonte.render(msg, True, cor)
    tela.blit(texto, [largura / 10, altura / 10])

def jogo():
    game_over = False
    game_close = False  
    x = (largura // 2) // tamanho_bloco * tamanho_bloco
    y = (altura // 2) // tamanho_bloco * tamanho_bloco
    x_direcao = 0
    y_direcao = 0
    cobra = []
    comprimento = 1   
    comida_x = random.randrange(0, largura // tamanho_bloco) * tamanho_bloco
    comida_y = random.randrange(0, altura // tamanho_bloco) * tamanho_bloco

    while not game_over:

        while game_close:
            tela.fill(preto)
            mensagem("Game Over! Aperte C para jogar de novo ou Q para sair", azul)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if evento.key == pygame.K_c:
                        jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                game_over = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    x_direcao = -tamanho_bloco
                    y_direcao = 0
                elif evento.key == pygame.K_RIGHT:
                    x_direcao = tamanho_bloco
                    y_direcao = 0
                elif evento.key == pygame.K_UP:
                    y_direcao = -tamanho_bloco
                    x_direcao = 0
                elif evento.key == pygame.K_DOWN:
                    y_direcao = tamanho_bloco
                    x_direcao = 0

        
        x += x_direcao
        y += y_direcao
        
        if x >= largura or x < 0 or y >= altura or y < 0:
            game_close = True

        tela.fill(preto)
        pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho_bloco, tamanho_bloco])      
        cabeca = [x, y]
        cobra.append(cabeca)

        if len(cobra) > comprimento:
            del cobra[0]
        
        for parte in cobra[:-1]:
            if parte == cabeca:
                game_close = True
        
        for parte in cobra:
            pygame.draw.rect(tela, verde, [parte[0], parte[1], tamanho_bloco, tamanho_bloco])

        pygame.display.update()
       
        if x == comida_x and y == comida_y:
            comida_x = random.randrange(0, largura // tamanho_bloco) * tamanho_bloco
            comida_y = random.randrange(0, altura // tamanho_bloco) * tamanho_bloco
            comprimento += 1

        clock.tick(velocidade)

    pygame.quit()
    quit()

jogo()