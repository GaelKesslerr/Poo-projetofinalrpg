from modelos.personagens import Personagem
from modelos.interfaces import Curavel, Equipavel
from modelos.itens import Arma
from excecoes.erros import (
    PersonagemMortoError,
    ManaInsuficienteError,
    ArmaInvalidaError,
    AlvoInvalidoError,
)


class Heroi(Personagem, Curavel):
    def __init__(self, nome, nivel, vida, ataque, defesa, reino):
        super().__init__(nome, nivel, vida, ataque, defesa)
        self._reino = reino

    @property
    def reino(self):
        return self._reino

    def _validar_acao(self, alvo=None):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        if alvo is not None:
            if not isinstance(alvo, Personagem):
                raise AlvoInvalidoError("O alvo precisa ser um Personagem.")
            if not alvo.vivo:
                raise PersonagemMortoError(alvo.nome)

    def atacar(self, alvo):
        self._validar_acao(alvo)
        dano = Personagem.calcular_dano(self._ataque, alvo.defesa)
        alvo.receber_dano(dano)
        return dano

    def habilidade_especial(self):
        self._validar_acao()
        return f"{self.nome} luta bravamente pelo reino de {self._reino}!"

    def receber_cura(self, quantidade):
        if not self.vivo:
            raise PersonagemMortoError(self.nome)
        if quantidade <= 0:
            raise ValueError("A quantidade de cura deve ser positiva.")
        vida_antes = self.vida
        self.vida = min(Personagem.VIDA_MAXIMA, self.vida + quantidade)
        curado = self.vida - vida_antes
        return f"{self.nome} recuperou {curado} pontos de vida! (HP atual: {self.vida})"

    def para_linha(self):
        tipo = self.__class__.__name__
        extra = ""
        if isinstance(self, Guerreiro):
            extra = self.arma.nome if self.arma else "Nenhuma"
        elif isinstance(self, Mago):
            extra = str(self.mana)
        elif isinstance(self, Arqueiro):
            extra = str(self.chance_critico)
        return f"{tipo};{self.nome};{self.nivel};{self.vida};{self._ataque};{self._defesa};{self._reino};{extra}"

    @classmethod
    def de_linha(cls, linha):
        partes = linha.strip().split(";")
        tipo, nome, nivel, vida, ataque, defesa, reino, extra = partes
        nivel, vida, ataque, defesa = int(nivel), int(vida), int(ataque), int(defesa)

        if tipo == "Guerreiro":
            heroi = Guerreiro(nome, nivel, vida, ataque, defesa, reino)
            if extra and extra != "Nenhuma":
                heroi.equipar(Arma(extra, 10, "Guerreiro"))
            return heroi
        elif tipo == "Mago":
            return Mago(nome, nivel, vida, ataque, defesa, reino, int(extra))
        elif tipo == "Arqueiro":
            return Arqueiro(nome, nivel, vida, ataque, defesa, reino, int(extra))
        raise ValueError(f"Tipo de herói desconhecido no arquivo: {tipo}")


class Guerreiro(Heroi, Equipavel):
    def __init__(self, nome, nivel, vida, ataque, defesa, reino, arma=None):
        super().__init__(nome, nivel, vida, ataque, defesa, reino)
        self.__arma = None
        if arma:
            if isinstance(arma, str):
                arma = Arma(arma, 10, "Guerreiro")
            self.equipar(arma)

    @property
    def arma(self):
        return self.__arma

    @classmethod
    def criar_guerreiro(cls, nome, reino="Lordaeron"):
        return cls(nome, 1, 130, 28, 15, reino, Arma("Espada Longa", 10, "Guerreiro"))

    def atacar(self, alvo):
        self._validar_acao(alvo)
        bonus = self.__arma.bonus_ataque if self.__arma else 5
        dano = Personagem.calcular_dano(self._ataque + bonus, alvo.defesa)
        alvo.receber_dano(dano)
        return dano

    def habilidade_especial(self):
        self._validar_acao()
        nome_arma = self.__arma.nome if self.__arma else "os punhos"
        return f"{self.nome} usa {nome_arma} para executar um Golpe Devastador!"

    def equipar(self, arma):
        if not isinstance(arma, Arma) or arma.tipo_permitido != "Guerreiro":
            raise ArmaInvalidaError(arma, "Guerreiros só equipam armas do tipo 'Guerreiro'.")
        self.__arma = arma
        return f"{self.nome} equipou {arma.nome} (+{arma.bonus_ataque} ATQ)!"

    def desequipar(self):
        if not self.__arma:
            raise ArmaInvalidaError("Nenhuma", "O guerreiro não possui arma equipada.")
        removida = self.__arma.nome
        self.__arma = None
        return f"{self.nome} desequipou {removida}."

    def __str__(self):
        arma_txt = self.__arma.nome if self.__arma else "Desarmado"
        return super().__str__() + f" | Classe: Guerreiro ({arma_txt})"


class Mago(Heroi):
    CUSTO_MAGIA = 20

    def __init__(self, nome, nivel, vida, ataque, defesa, reino, mana=100):
        super().__init__(nome, nivel, vida, ataque, defesa, reino)
        self.mana = mana

    @property
    def mana(self):
        return self.__mana

    @mana.setter
    def mana(self, valor):
        if valor < 0:
            raise ValueError("A mana não pode ser negativa.")
        self.__mana = valor

    def atacar(self, alvo):
        self._validar_acao(alvo)
        if self.__mana < Mago.CUSTO_MAGIA:
            raise ManaInsuficienteError(Mago.CUSTO_MAGIA, self.__mana)
        self.__mana -= Mago.CUSTO_MAGIA
        dano = Personagem.calcular_dano(self._ataque + 12, alvo.defesa)
        alvo.receber_dano(dano)
        return dano

    def habilidade_especial(self):
        self._validar_acao()
        if self.__mana < 30:
            raise ManaInsuficienteError(30, self.__mana)
        self.__mana -= 30
        return f"{self.nome} conjura Bola de Fogo! (Mana restante: {self.__mana})"

    def __str__(self):
        return super().__str__() + f" | Classe: Mago (Mana: {self.__mana})"


class Arqueiro(Heroi, Equipavel):
    def __init__(self, nome, nivel, vida, ataque, defesa, reino, chance_critico=35):
        super().__init__(nome, nivel, vida, ataque, defesa, reino)
        self.chance_critico = chance_critico
        self.__arma = Arma("Arco Curto", 8, "Arqueiro")

    @property
    def chance_critico(self):
        return self.__chance_critico

    @chance_critico.setter
    def chance_critico(self, valor):
        if valor < 0 or valor > 100:
            raise ValueError("A chance de crítico deve estar entre 0 e 100%.")
        self.__chance_critico = valor

    @property
    def arma(self):
        return self.__arma

    def atacar(self, alvo):
        self._validar_acao(alvo)
        bonus = self.__arma.bonus_ataque if self.__arma else 0
        dano_base = Personagem.calcular_dano(self._ataque + bonus, alvo.defesa)
        rolagem = Personagem.rolar_dado(100)
        if rolagem <= self.__chance_critico:
            dano_base *= 2
        alvo.receber_dano(dano_base)
        return dano_base

    def habilidade_especial(self):
        self._validar_acao()
        return f"{self.nome} dispara Flecha Precisa ({self.__chance_critico}% de chance de crítico)!"

    def equipar(self, arma):
        if not isinstance(arma, Arma) or arma.tipo_permitido != "Arqueiro":
            raise ArmaInvalidaError(arma, "Arqueiros só equipam armas do tipo 'Arqueiro'.")
        self.__arma = arma
        return f"{self.nome} equipou {arma.nome} (+{arma.bonus_ataque} ATQ)!"

    def desequipar(self):
        if not self.__arma:
            raise ArmaInvalidaError("Nenhuma", "O arqueiro não possui arco equipado.")
        removida = self.__arma.nome
        self.__arma = None
        return f"{self.nome} desequipou {removida}."

    def __str__(self):
        arma_txt = self.__arma.nome if self.__arma else "Desarmado"
        return super().__str__() + f" | Classe: Arqueiro ({arma_txt})"
