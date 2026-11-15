import pygame
import sys
from carregar_todas_imagens import carregar_imagens
from embaralhar import  espalhar_cartas_baralho



def telanivel_facil():
    #global  matriz_cartas_frutas, lista_frutas, 
    pygame.init()      
    largura, altura = 867,867  # Criar janela
    tela = pygame.display.set_mode((largura, altura))
    fundo = pygame.image.load("fundo.png")   #Carregar a imagem com mais rapidez atraves da função convert    
    fundo = pygame.transform.scale(fundo, (138, 138))  
    fundo_rect = fundo.get_rect(topleft=(63,63))
    pygame.display.set_caption("Aloma Jogo tela")

    lista_frutas = carregar_imagens("frutas", (138, 138)) # receber as imagens
    matriz_cartas_frutas =  espalhar_cartas_baralho(lista_frutas,fundo) #chama as cartas embaralhadas

  
    preto = (0,0,0)  #Cores 
    
    lista_de_cartas_abertas = []
    tempo_inicio = 0
    bloquear_clicks = False # Variável de controle, para bloquear o click de mais de duas cartas
        
    
    # Loop principal
    rodando = True
    while rodando:       
        

       
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False         
            
            if evento.type == pygame.MOUSEBUTTONDOWN and not bloquear_clicks:   # Idetifica o click e quando a variável estiver true, e click não deve aceitar             
                if evento.button == 1: # Botão esquerdo do mouse
                    pos_mouse = evento.pos # Pega a coordenada (x, y) do clique                   
                    
                    for linha in matriz_cartas_frutas:# Percorre a matriz para ver qual carta foi clicada
                        for carta in linha:                            
                            if carta["rect"].collidepoint(pos_mouse) and not carta["aberta"] and not carta["encontrada"]:# Se o mouse clicou dentro do rect dessa carta e ela não está aberta, e nem foi encontrada...                                
                                if len(lista_de_cartas_abertas) < 2: # Somente add as cartas quando a lista for menor que 2
                                    carta["aberta"] = True # Vira a carta
                                    lista_de_cartas_abertas.append(carta) # e adicione ela na lista de cartas abertas

                        if len(lista_de_cartas_abertas) == 2 and not bloquear_clicks:
                            bloquear_clicks = True
                            tempo_inicio = pygame.time.get_ticks()
                            

            if bloquear_clicks:
                tempo_atual = pygame.time.get_ticks()

                if tempo_atual - tempo_inicio >= 3000:
                    carta1 = lista_de_cartas_abertas[0]
                    carta2 = lista_de_cartas_abertas[1]

                    if carta1["nome"] == carta2["nome"]:

                        carta1["encontrada"] = True
                        carta2["encontrada"] = True                        

                    else:
                        carta1["aberta"] = False
                        carta2["aberta"] = False
                        

        lista_de_cartas_abertas.clear() 
        bloquear_clicks = False 
        tempo_inicio = 0
                                                            
   

                                
        
        tela.fill(preto) # Preencher tela com preto

        for linha in matriz_cartas_frutas: # Esse loop mostra a carta
            for carta in linha:
                if carta["aberta"]:                
                    tela.blit(carta["imagem"], carta["rect"])
                else:
                    tela.blit(fundo, carta["rect"])  # fundo padrão        


       

        pygame.display.flip() 

    pygame.quit()
    sys.exit()

telanivel_facil()