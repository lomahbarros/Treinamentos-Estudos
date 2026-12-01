import pygame
import sys
from carregar_todas_imagens import carregar_imagens # Modulo para carregar todas as imagens
from embaralhar import  espalhar_cartas_baralho # Modulo para espalhar as cartas
import random



def telanivel_facil(): # Função que chama o jogo facil     
    pygame.init()  
    largura, altura = 867,867  # Criar janela
    tela = pygame.display.set_mode((largura, altura))
    fundo = pygame.image.load("fundo.png")   #Carregar a imagem carta fundo  
    fundo = pygame.transform.scale(fundo, (138, 138))      
    pygame.display.set_caption("Aloma Jogo tela")
    fonte1 = pygame.font.SysFont(None, 25) # Fonte no menu
    fonte2 = pygame.font.SysFont(None, 100) # Fonte para encerrar o jogo
    rosafinal = (247, 37, 133)
    textofinal = fonte2.render("Você Venceu!",True,rosafinal)
    texto_rect_final = textofinal.get_rect(center=(433, 433))
    click_carta = pygame.mixer.Sound("Metronome.mp3")   # Carrega na memôria o efeito do click da carta
    click_carta_encontrada = pygame.mixer.Sound("cartaencontrada.mp3")
    
    tempo_disprado = pygame.time.get_ticks() # Iniciar cronometro para o jogo
    fonte_cronometro = pygame.font.SysFont('verdana', 20) # Cria a fonte do cronometro
    
  

    lista_frutas = carregar_imagens("frutas", (138, 138)) # lista para receber as imagens carregadas pelo from carregar_todas_imagens import carregar_imagens
    matriz_cartas_frutas =  espalhar_cartas_baralho(lista_frutas,fundo) # Usa a lista recebida do from carregar_todas_imagens import carregar_imagens para criar a matriz
    preto = (0, 0, 0)  #Cores 
    
    lista_de_cartas_abertas = [] # Lista para armazenar as cartas que vão sendo abertas durante o jogo
    tempo_inicio = 0
    bloquear_clicks = False # Variável de controle, para bloquear o click de mais de duas cartas
    pontos = 0       
    
    confetes = []

    for i in range(1000): # Criação de uma lista de bolinhas para servir como confetes aos encerrar
        confete = {"x": random.randint(0, largura),"y": random.randint(-500, 0),"cor": random.choice([ (255,0,0),(0,255,0), (0,0,255), (255,255,0),  (255,0,255) ]), "vel": random.randint(2,8) }
        confetes.append(confete)

    rodando = True   # Loop principal
    while rodando:
        tempo_em_jogo = pygame.time.get_ticks() # Dentro do lop, para capturar a cada freme
        tempo_decorrido = (tempo_disprado - tempo_em_jogo) // 1000    

        texto_tempo = fonte_cronometro.render( f"Tempo: {tempo_decorrido}s",True,(255,255,255)) #Cria o texto do cronometro

        

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False      
            
            if evento.type == pygame.MOUSEBUTTONDOWN and not bloquear_clicks:   # Idetifica o click e quando a variável estiver true, e click não deve aceitar             
                if evento.button == 1: # Botão esquerdo do mouse
                    pos_mouse = evento.pos # Pega a coordenada (x, y) do clique 
                    click_carta.play() # Play na misica                  
                    
                    for linha in matriz_cartas_frutas:# Percorre a matriz para ver qual carta foi clicada
                        for carta in linha:                            
                            if carta["rect"].collidepoint(pos_mouse) and not carta["aberta"] and not carta["encontrada"]:# Se o mouse clicou dentro do rect dessa carta e ela não está aberta, e nem foi encontrada...                                
                                if len(lista_de_cartas_abertas) < 2: # Somente add as cartas quando a lista for menor que 2
                                    carta["aberta"] = True # Vira a carta para ser desenhada na tela
                                    lista_de_cartas_abertas.append(carta) # e adicione ela na lista de cartas abertas para fazer a verificação de igualdade

                        if len(lista_de_cartas_abertas) == 2 and not bloquear_clicks: # Se a lista é 2 e o bloqueio de clik ainda é not
                            bloquear_clicks = True
                            tempo_inicio = pygame.time.get_ticks()
                            

        if bloquear_clicks: # Se o clik foi bloquado, que só acontece quando há duas cartas dentro da lista de lista_de_cartas_abertas
            tempo_agora = pygame.time.get_ticks()

            if tempo_agora - tempo_inicio >= 1000:

                carta1 = lista_de_cartas_abertas[0]
                carta2 = lista_de_cartas_abertas[1]

                if carta1["nome"] == carta2["nome"]:
                    pontos +=10
                    click_carta_encontrada.play()

                    carta1["encontrada"] = True
                    carta2["encontrada"] = True 
                    carta1["aberta"] = False # Fechar as cartas para não entrar na lista de cartas abertas
                    carta2["aberta"] = False # Fechar as cartas para não entrar na lista de cartas abertas
                    
                    


                else:
                    carta1["aberta"] = False
                    carta2["aberta"] = False
                    

                lista_de_cartas_abertas.clear() 
                bloquear_clicks = False 
                tempo_inicio = 0

 
                                                            
   

        tela.fill(preto) # Preencher tela com preto                       
        

        for linha in matriz_cartas_frutas: # Esse loop mostra a carta
            for carta in linha:
                if carta["aberta"] or carta["encontrada"] :                
                    tela.blit(carta["imagem"], carta["rect"])
                else:
                    tela.blit(fundo, carta["rect"])  # fundo padrão        

        texto_pontos = fonte1.render(f"Pontuação = {pontos} ", True, (255, 255, 255)) # Esqueleto do titulo
        texto_tempo = fonte_cronometro.render( f"Tempo: {tempo_decorrido}s", True,(255,0,255)) 
        texto_rect = texto_pontos.get_rect(center=(largura//2, altura//2)) 
        texto_cronometro_rect = texto_tempo.get_rect(topleft=(20,20)) # posicionado o texto        
        tela.blit(texto_pontos, texto_rect)
        tela.blit(texto_tempo,texto_cronometro_rect)

        if pontos == 80: # Se chegar na pontuação maxima, tela fil é preto, e bolinhas na tela
            tela.fill(preto)            
            for confete in confetes:                
                pygame.draw.circle(  tela, confete["cor"], (confete["x"], confete["y"]),  5 )
                confete["y"] += confete["vel"]  
            tela.blit(textofinal, texto_rect_final)

        
                 
                             

        pygame.display.flip() 

    pygame.quit()
    sys.exit()

#telanivel_facil()