#embaralha somente o texto e nao a imagem das frutas
import pygame
import random


def espalhar_cartas_baralho(Lista_Das_Imagens_Carregadas, fundo):
    cartas = random.sample(Lista_Das_Imagens_Carregadas, 8)  

    cartas *= 2
    random.shuffle(cartas)     # embaralha    

    x_inicial = 63
    y_inicial = 63
    tamanho_do_fundo = 138   
    espacamento = 62

    matriz4_4frutas = [] # Crio a matriz
    indice = 0
    for l in range(4):
        linha = [] # lista para criar a 4 linha
        for c in range(4):
            # coluna= []
            # Calcular posicao da carta
            x = x_inicial + c * (tamanho_do_fundo + espacamento) # O valor de x é x inicial + o indice da coluna ...
            y = y_inicial + l * (tamanho_do_fundo + espacamento)
            rect = pygame.Rect(x, y, tamanho_do_fundo, tamanho_do_fundo)
            

            carta = {
                "imagem": cartas[indice]["imagem"],   # nome da imagem embaralhada aqui agora,tem imagem e nome
                "nome": cartas[indice]["nome"], # inserido novo no docionario com nome das cartas que vem do modulo carregar imagens como tupla, a img e o arquivo que é o nome
                "rect": rect,               # posição na tela
                "aberta": False,  # estado inicial (fechada)
                "encontrada": False,
                "fundo": fundo             # verso da carta        #ACREDITO QUE SEJA NECESSARIO CARREGAR TBM NESSE MODULO 
            }
            linha.append(carta)
            indice += 1
        matriz4_4frutas.append(linha)   
    
   
    return matriz4_4frutas

#espalhar_cartas_baralho()

def espalhar_cartas_baralho2(Lista_Das_Imagens_Carregadas, fundo):
    cartas = random.sample(Lista_Das_Imagens_Carregadas, 18)  

    cartas *= 2
    random.shuffle(cartas)     # embaralha    

    x_inicial = 46
    y_inicial = 46
    tamanho_do_fundo = 90   
    espacamento = 46

    matriz6_6frutas = [] # Crio a matriz
    indice = 0
    for l in range(6):
        linha = [] # lista para criar a 4 linha
        for c in range(6):
            # coluna= []
            # Calcular posicao da carta
            x = x_inicial + c * (tamanho_do_fundo + espacamento) # O valor de x é x inicial + o indice da coluna ...
            y = y_inicial + l * (tamanho_do_fundo + espacamento)
            rect = pygame.Rect(x, y, tamanho_do_fundo, tamanho_do_fundo)
            

            carta = {
                "imagem": cartas[indice]["imagem"],   # nome da imagem embaralhada aqui agora,tem imagem e nome
                "nome": cartas[indice]["nome"], # inserido novo no docionario com nome das cartas que vem do modulo carregar imagens como tupla, a img e o arquivo que é o nome
                "rect": rect,               # posição na tela
                "aberta": False,  # estado inicial (fechada)
                "encontrada": False,
                "fundo": fundo             # verso da carta        #ACREDITO QUE SEJA NECESSARIO CARREGAR TBM NESSE MODULO 
            }
            linha.append(carta)
            indice += 1
        matriz6_6frutas.append(linha)   
    
   
    return matriz6_6frutas


def espalhar_cartas_baralho3(Lista_Das_Imagens_Carregadas, fundo):
    cartas = random.sample(Lista_Das_Imagens_Carregadas, 32)  

    cartas *= 2
    random.shuffle(cartas)     # embaralha    

    x_inicial = 26
    y_inicial = 26
    tamanho_do_fundo = 80  
    espacamento = 26

    matriz6_6frutas = [] # Crio a matriz
    indice = 0
    for l in range(8):
        linha = [] # lista para criar a 4 linha
        for c in range(8):
            # coluna= []
            # Calcular posicao da carta
            x = x_inicial + c * (tamanho_do_fundo + espacamento) # O valor de x é x inicial + o indice da coluna ...
            y = y_inicial + l * (tamanho_do_fundo + espacamento)
            rect = pygame.Rect(x, y, tamanho_do_fundo, tamanho_do_fundo)
            

            carta = {
                "imagem": cartas[indice]["imagem"],   # nome da imagem embaralhada aqui agora,tem imagem e nome
                "nome": cartas[indice]["nome"], # inserido novo no docionario com nome das cartas que vem do modulo carregar imagens como tupla, a img e o arquivo que é o nome
                "rect": rect,               # posição na tela
                "aberta": False,  # estado inicial (fechada)
                "encontrada": False,
                "fundo": fundo             # verso da carta        #ACREDITO QUE SEJA NECESSARIO CARREGAR TBM NESSE MODULO 
            }
            linha.append(carta)
            indice += 1
        matriz6_6frutas.append(linha)   
    
   
    return matriz6_6frutas




