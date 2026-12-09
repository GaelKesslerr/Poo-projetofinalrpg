class RPGError(Exception):
    """Exceção base para todos os erros do sistema de RPG."""
    pass


class PersonagemMortoError(RPGError):
    def __init__(self, nome):
        self.nome = nome
        super().__init__(f"O personagem '{nome}' está morto e não pode agir ou receber esta ação.")


class ManaInsuficienteError(RPGError):
    def __init__(self, necessario, atual):
        self.necessario = necessario
        self.atual = atual
        super().__init__(f"Mana insuficiente! Necessário: {necessario}, atual: {atual}.")


class ArmaInvalidaError(RPGError):
    def __init__(self, arma, motivo="Arma inválida ou incompatível com a classe."):
        self.arma = arma
        super().__init__(f"Não foi possível equipar '{arma}': {motivo}")


class AlvoInvalidoError(RPGError):
    def __init__(self, mensagem="O alvo ou opção selecionada é inválida."):
        super().__init__(mensagem)
