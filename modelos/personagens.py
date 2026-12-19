import random
from abc import ABC, abstractmethod


class Personagem(ABC):
    VIDA_MAXIMA = 200
    total_personagens = 0

    def __init__(self, nome, nivel, vida, ataque, defesa):
        Personagem.total_personagens += 1
        self.__codigo = Personagem.total_personagens
        self.nome = nome
        self.nivel = nivel
        self.vida = vida
        self._ataque = ataque
        self._defesa = defesa

    def __validar_vida(self, valor):
        if valor < 0 or valor > Personagem.VIDA_MAXIMA:
            raise ValueError(f"A vida deve estar entre 0 e {Personagem.VIDA_MAXIMA}.")

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor or not valor.strip():
            raise ValueError("O nome do personagem não pode ser vazio.")
        self.__nome = valor.strip()

    @property
    def nivel(self):
        return self.__nivel

    @nivel.setter
    def nivel(self, valor):
        if valor < 1:
            raise ValueError("O nível deve ser pelo menos 1.")
        self.__nivel = valor

    @property
    def vida(self):
        return self.__vida

    @vida.setter
    def vida(self, valor):
        self.__validar_vida(valor)
        self.__vida = valor

    @property
    def ataque(self):
        return self._ataque

    @ataque.setter
    def ataque(self, valor):
        if valor < 0:
            raise ValueError("O ataque não pode ser negativo.")
        self._ataque = valor

    @property
    def defesa(self):
        return self._defesa

    @defesa.setter
    def defesa(self, valor):
        if valor < 0:
            raise ValueError("A defesa não pode ser negativa.")
        self._defesa = valor

    @property
    def vivo(self):
        return self.__vida > 0

    @property
    def poder_total(self):
        return (self._ataque + self._defesa) * self.__nivel

    def receber_dano(self, dano):
        if dano < 0:
            raise ValueError("O dano não pode ser negativo.")
        nova_vida = max(0, self.__vida - dano)
        self.__vida = nova_vida

    def subir_nivel(self):
        self.__nivel += 1
        self._ataque += 3
        self._defesa += 2
        self.__vida = min(Personagem.VIDA_MAXIMA, self.__vida + 20)

    @staticmethod
    def calcular_dano(ataque, defesa):
        return max(1, ataque - defesa)

    @staticmethod
    def rolar_dado(lados=20):
        return random.randint(1, lados)

    @abstractmethod
    def atacar(self, alvo):
        pass

    @abstractmethod
    def habilidade_especial(self):
        pass

    def __str__(self):
        status = "Vivo" if self.vivo else "Morto"
        return (
            f"[#{self.__codigo}] {self.__nome} - Nível {self.__nivel} "
            f"- Vida: {self.__vida}/{Personagem.VIDA_MAXIMA} "
            f"- ATQ: {self._ataque} - DEF: {self._defesa} ({status})"
        )
