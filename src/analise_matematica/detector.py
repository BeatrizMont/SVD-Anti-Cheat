import numpy as np
import os
from src.analise_matematica.analisador import AnalisadorMatematico

class DetectorDeBot:
    def __init__(self, arquivo_dados="dados/historico_tempos.csv"):
        self.arquivo_dados = arquivo_dados
        self.analisador = AnalisadorMatematico()
        self.motivo_deteccao = "Humano identificado."

    def obter_ultima_jogada(self):
        if not os.path.exists(self.arquivo_dados):
            return None
        
        try:
            with open(self.arquivo_dados, 'r') as f:
                linhas = [linha for linha in f if linha.strip()]
                
            if not linhas:
                return None
                
            ultima_linha = linhas[-1].strip().split(',')
            ultima_jogada = np.array([float(x) for x in ultima_linha])
            
            if len(ultima_jogada) != 16:
                return None # se a linha lida não tiver os 16 deltas exatos, barra a analise
                
            return ultima_jogada
        except Exception:
            return None

    def analisar_ultima_jogada(self):
            vetor_jogada = self.obter_ultima_jogada()
            if vetor_jogada is None: return "ERRO", 0.0
                
            matriz_dinamica = self.analisador.extrair_matriz_dinamica(vetor_jogada)
            valores_singulares = self.analisador.calcular_valores_singulares(matriz_dinamica)
            
            s1 = valores_singulares[0]
            s2 = valores_singulares[1]
        
            razao = s1 / sum(valores_singulares[1:])

            if razao > 6.0:
                self.motivo_deteccao = "MOTIVO: 1º valor singular domina o somatório dos autovalores."
                eh_bot = True
            elif s2 < 80.0 and razao > 4.5:
                self.motivo_deteccao = "MOTIVO: Concentração no subespaço primário;\nsegunda componente desprovida de covariância."
                eh_bot = True
            else:
                self.motivo_deteccao = "Humano identificado."
                eh_bot = False
            
            eh_bot = (razao > 6.0) or (s2 < 80.0 and razao > 4.5)
            
            return eh_bot, (s1 / sum(valores_singulares)) * 100
