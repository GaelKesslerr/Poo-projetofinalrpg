import random
from modelos.personagens import Personagem
from excecoes.erros import PersonagemMortoError


class Monstro(Personagem):
    def __init__(self, nome, nivel, vida, ataque, defesa, origem):
        super().__init__(nome, nivel, vida, ataque, defesa)
        self._origem = origem

    @property
    def origem(self):
        return self._origem

    @classmethod
    def aleatorio(cls):
        opcoes = [
            Golem("Pedregulho", 3, 140, 22, 18, "Montanhas", 40),
            Golem("Colosso de Granito", 4, 170, 26, 22, "Cavernas", 55),
            MortoVivo("Zumbi Errante", 2, 85, 20, 8, "Cemitério", "Mordida Sombria"),
            MortoVivo("Cavaleiro Espectral", 4, 110, 28, 12, "Catacumbas", "Toque Gélido"),
        ]
        return random.choice(opcoes)

    def atacar(self, alvo):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        if not alvo.vivo:
            raise PersonagemMortoError(alvo.nome)
        dano = Personagem.calcular_dano(self._ataque, alvo.defesa)
        alvo.receber_dano(dano)
        return dano

    def habilidade_especial(self):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        return f"{self.nome} ruge ameaçadoramente vindo de {self._origem}!"


class Golem(Monstro):
    def __init__(self, nome, nivel, vida, ataque, defesa, origem, resistencia):
        super().__init__(nome, nivel, vida, ataque, defesa, origem)
        self.resistencia = resistencia

    def atacar(self, alvo):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        if not alvo.vivo:
            raise PersonagemMortoError(alvo.nome)
        dano = Personagem.calcular_dano(self._ataque + 6, alvo.defesa)
        alvo.receber_dano(dano)
        return dano

    def habilidade_especial(self):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        self._defesa += 5
        return f"{self.nome} endurece sua pele rochosa (+5 DEF, resistência {self.resistencia})!"


class MortoVivo(Monstro):
    def __init__(self, nome, nivel, vida, ataque, defesa, origem, tipo_morte):
        super().__init__(nome, nivel, vida, ataque, defesa, origem)
        self.tipo_morte = tipo_morte

    def habilidade_especial(self):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        return f"{self.nome} invoca o poder de {self.tipo_morte}!"
