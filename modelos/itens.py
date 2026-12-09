class Arma:
    def __init__(self, nome, bonus_ataque, tipo_permitido):
        self.nome = nome
        self.bonus_ataque = bonus_ataque
        self.tipo_permitido = tipo_permitido

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor or not valor.strip():
            raise ValueError("O nome da arma não pode ser vazio.")
        self.__nome = valor.strip()

    @property
    def bonus_ataque(self):
        return self.__bonus_ataque

    @bonus_ataque.setter
    def bonus_ataque(self, valor):
        if valor <= 0:
            raise ValueError("O bônus de ataque da arma deve ser maior que zero.")
        self.__bonus_ataque = valor

    def __str__(self):
        return f"{self.nome} (+{self.bonus_ataque} ATQ | {self.tipo_permitido})"


class Pocao:
    def __init__(self, nome, cura):
        self.nome = nome
        self.cura = cura

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor or not valor.strip():
            raise ValueError("O nome da poção não pode ser vazio.")
        self.__nome = valor.strip()

    @property
    def cura(self):
        return self.__cura

    @cura.setter
    def cura(self, valor):
        if valor <= 0:
            raise ValueError("O valor de cura da poção deve ser positivo.")
        self.__cura = valor

    def __str__(self):
        return f"{self.nome} (+{self.cura} HP)"
