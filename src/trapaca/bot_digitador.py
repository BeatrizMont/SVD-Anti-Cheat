#bot_digitalizador.py
import time
import random

class BotDigitador:
    def __init__(self, atraso_base=0.1, usar_ruido=False):
        self.atraso_base = atraso_base
        self.usar_ruido = usar_ruido
        self.proxima_tecla_tempo = 0
        self.indice_atual = 0

    def agendar_proxima_acao(self):
        self.proxima_tecla_tempo = time.time() + self.calcular_atraso()
        print(f"BOT - Ruído ativado: {self.usar_ruido}")

    def calcular_atraso(self):
        if self.usar_ruido:
            return self.atraso_base + random.uniform(-0.04, 0.04)
        return self.atraso_base

    def obter_tecla(self, sequencia_alvo, tempo_atual):

        if self.indice_atual >= len(sequencia_alvo):
            return 0

        if tempo_atual >= self.proxima_tecla_tempo:
            tecla = ord(sequencia_alvo[self.indice_atual]) # converte a letra para o código numérico
            self.indice_atual += 1
            
            # agenda a próxima tecla
            self.proxima_tecla_tempo = tempo_atual + self.calcular_atraso()
            return tecla
            
        return 0 # se ainda não é a hora de apertar, retorna zero (nenhuma tecla)