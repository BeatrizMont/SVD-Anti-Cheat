import time
import os
import csv

class GravadorDeTempos:
    def __init__(self):
        self.tempos_absolutos = []
        self.vetor_deltas = []

    def resetar(self):
        self.tempos_absolutos = []
        self.vetor_deltas = []

    def registrar_tecla(self):
        self.tempos_absolutos.append(time.time())

    def calcular_vetor_deltas(self):
        self.vetor_deltas = []
        # Calcula as diferenças entre os tempos sucessivos
        for i in range(1, len(self.tempos_absolutos)):
            delta = self.tempos_absolutos[i] - self.tempos_absolutos[i - 1]
            self.vetor_deltas.append(round(delta * 1000, 2))
        return self.vetor_deltas

    def salvar_dados(self, arquivo_destino="dados/historico_tempos.csv"):
        os.makedirs("dados", exist_ok=True)
        if len(self.vetor_deltas) > 0:
            with open(arquivo_destino, mode='a', newline='') as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerow(self.vetor_deltas)