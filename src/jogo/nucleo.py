import random
import time
import raylib as rl
from src.jogo.gravador import GravadorDeTempos
from src.analise_matematica.detector import DetectorDeBot
from src.trapaca.bot_digitador import BotDigitador

class InterfaceJogo:
    def __init__(self, tamanho_sequencia=17):
        self.largura_tela = 1050
        self.altura_tela = 500
        self.gravador = GravadorDeTempos()
        self.estado = "MENU"
        self.modo_bot = None
        self.resetar_jogo()

    def resetar_jogo(self):
        letras_validas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        
        self.sequencia = [random.choice(letras_validas) for _ in range(17)]
        self.indice_atual = 0
        self.gravador.resetar() 
        self.resultado_bot = ""
        self.motivo_explicacao = ""
        self.singular_dominante = 0.0

    def iniciar(self):
        rl.InitWindow(self.largura_tela, self.altura_tela, b"COCADA Anti-Cheat")
        rl.SetTargetFPS(60)
        while not rl.WindowShouldClose():
            self.atualizar_jogo()
            self.desenhar_jogo()
        rl.CloseWindow()

    def atualizar_jogo(self):
        if self.estado == "MENU":
            if rl.IsKeyPressed(rl.KEY_ONE):
                self.modo_bot = None; self.estado = "CONTAGEM"; self.tempo_inicio_contagem = time.time()
            elif rl.IsKeyPressed(rl.KEY_TWO):
                self.modo_bot = "SIMPLES"; self.estado = "CONTAGEM"; self.tempo_inicio_contagem = time.time()
            elif rl.IsKeyPressed(rl.KEY_THREE):
                self.modo_bot = "AVANCADO"; self.estado = "CONTAGEM"; self.tempo_inicio_contagem = time.time()
        
        elif self.estado == "CONTAGEM":
            if time.time() - self.tempo_inicio_contagem > 3.0:
                self.estado = "JOGANDO"
                if self.modo_bot:
                    self.bot = BotDigitador(atraso_base=0.15, usar_ruido=(self.modo_bot=="AVANCADO"))
                    self.bot.agendar_proxima_acao()

        elif self.estado == "JOGANDO":
            tecla = self.bot.obter_tecla(self.sequencia, time.time()) if self.modo_bot else rl.GetKeyPressed()
            if tecla > 0 and chr(tecla).upper() == self.sequencia[self.indice_atual]:
                self.gravador.registrar_tecla()
                self.indice_atual += 1
                if self.indice_atual == len(self.sequencia): self.finalizar_jogo()
        
        elif self.estado == "FIM" and rl.IsKeyPressed(rl.KEY_ENTER):
            self.estado = "MENU"; self.resetar_jogo()

    def finalizar_jogo(self):
            self.estado = "FIM"
            self.gravador.calcular_vetor_deltas()
            self.gravador.salvar_dados()
            detector = DetectorDeBot()
            eh_bot, self.singular_dominante = detector.analisar_ultima_jogada()
            
            if eh_bot:
                self.resultado_bot = "Comportamento Artificial"
                self.motivo_explicacao = detector.motivo_deteccao 
            else:
                self.resultado_bot = "Humano"
                self.motivo_explicacao = "Nenhum padrão artificial detectado."

    def desenhar_jogo(self):
        rl.BeginDrawing()
        rl.ClearBackground(rl.DARKGRAY)

        if self.estado == "MENU":
            rl.DrawText(b"COCADA: SELECIONE O MODO", 350, 50, 30, rl.WHITE)
            rl.DrawText(b"[1] JOGAR MANUAL", 400, 180, 25, rl.GREEN)
            rl.DrawText(b"[2] BOT SIMPLES", 400, 280, 25, rl.BLUE)
            rl.DrawText(b"[3] BOT AVANCADO", 400, 380, 25, rl.MAROON)
        
        elif self.estado == "CONTAGEM":
            rl.DrawText(b"PREPARANDO...", 430, 220, 30, rl.YELLOW)
        
        elif self.estado == "JOGANDO":
            for i, letra in enumerate(self.sequencia):
                cor = rl.GREEN if i < self.indice_atual else (rl.WHITE if i == self.indice_atual else rl.GRAY)
                tamanho = 60 if i == self.indice_atual else 40
                pos_x = 80 + (i * 55)
                rl.DrawText(letra.encode(), pos_x, 200, tamanho, cor)
            
            rl.DrawText(f"RESTAM: {len(self.sequencia) - self.indice_atual}".encode(), 470, 300, 20, rl.GRAY)
            
        elif self.estado == "FIM":
            cor = rl.RED if "Artificial" in self.resultado_bot else rl.GREEN
            rl.DrawRectangle(200, 100, 650, 300, rl.BLACK)
            rl.DrawText(f"STATUS: {self.resultado_bot}".encode(), 250, 150, 28, cor)
            rl.DrawText(f"CAPACIDADE DE REPRESENTAR A MATRIZ ORIGINAL\nUSANDO O PCA1 : {self.singular_dominante:.2f}%".encode(), 250, 200, 20, rl.WHITE)
            rl.DrawText(f"{self.motivo_explicacao}".encode(), 250, 240, 18, rl.YELLOW)
            rl.DrawText(b"[ ENTER ] Menu    [ ESC ] Sair", 350, 350, 18, rl.LIGHTGRAY)

        rl.EndDrawing()