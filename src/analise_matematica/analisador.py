import numpy as np

class AnalisadorMatematico:
    def extrair_matriz_dinamica(self, vetor_deltas):
        return np.array(vetor_deltas).reshape(4, 4) # transforma o vetor de 16 elementos em uma matriz 4x4

    def calcular_valores_singulares(self, matriz_dados):
        _, valores_singulares, _ = np.linalg.svd(matriz_dados, full_matrices=False)
        return valores_singulares

