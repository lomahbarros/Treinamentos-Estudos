import os
import pygame
pygame.init()

#largura, altura = 867,867
#tela = pygame.display.set_mode((largura,altura))


def carregar_imagens(pasta, tamanho=(138,138)): # o nome da pasta frutas deve ser chamado no momento de chamar essa função para o programa principal
    imagens = [] # Lista vazia para imagens
   

    #print(pasta)
    #print(type(pasta))
    
    for arquivo in os.listdir(pasta): #  lista com os nomes de todos os arquivos
        if arquivo.endswith(".png"): # serve para verificar se uma string termina com um sufixo específico
            caminho = os.path.join(pasta,arquivo)
            img = pygame.image.load(caminho).convert_alpha() # Carrega cada arqv
            img = pygame.transform.scale(img, tamanho)  # redimensiona cada arqv
            imagens.append({
                "imagem": img,
                "nome": arquivo
            }) # adiciona cada arv na lista com o seu vetor e o seu nome 
    return imagens

#carregar_imagens("frutas")
#retirar comentario para executar somente a funcao fora do jogo
#Select Default Profile 

# Crie uma lista vazia chamada imagens.
#  Para cada arquivo da pasta informada, se o arquivo terminar com
# ".png", monte o caminho completo do arquivo, carregue a imagem, redimensione-a para o 
# tamanho informado e adicione-a à lista de imagens. Ao final, devolva a lista contendo todas as imagens carregadas.
