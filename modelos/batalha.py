import os
from datetime import datetime
from modelos.herois import Heroi
from modelos.interfaces import Curavel
from excecoes.erros import AlvoInvalidoError, PersonagemMortoError


class Batalha:
    MAX_COMBATENTES = 6
    ARQUIVO_PERSONAGENS = os.path.join("dados", "personagens.txt")
    ARQUIVO_LOG = os.path.join("dados", "log_batalhas.txt")

    def __init__(self):
        self.__herois = []
        self.__turno = 1

    @property
    def herois(self):
        return list(self.__herois)

    @property
    def turno(self):
        return self.__turno

    def adicionar_heroi(self, heroi):
        if len(self.__herois) >= Batalha.MAX_COMBATENTES:
            raise AlvoInvalidoError(f"Limite máximo de {Batalha.MAX_COMBATENTES} heróis atingido.")
        self.__herois.append(heroi)
        return f"Herói '{heroi.nome}' adicionado ao grupo!"

    def buscar_heroi(self, indice):
        if indice < 0 or indice >= len(self.__herois):
            raise AlvoInvalidoError("Índice de herói inválido.")
        return self.__herois[indice]

    def executar_turno(self, heroi, monstro, acao="atacar", pocao=None):
        if not heroi.vivo:
            raise PersonagemMortoError(heroi.nome)
        if not monstro.vivo:
            raise PersonagemMortoError(monstro.nome)

        eventos = [f"--- Turno {self.__turno} ---"]

        if acao == "atacar":
            dano = heroi.atacar(monstro)
            eventos.append(f"{heroi.nome} atacou {monstro.nome} causando {dano} de dano! (HP Monstro: {monstro.vida})")
        elif acao == "habilidade":
            efeito = heroi.habilidade_especial()
            dano = 15 + (heroi.nivel * 2)
            monstro.receber_dano(dano)
            eventos.append(f"{efeito} Causou {dano} de dano especial! (HP Monstro: {monstro.vida})")
        elif acao == "pocao" and pocao is not None:
            if not isinstance(heroi, Curavel):
                raise AlvoInvalidoError("Este personagem não pode ser curado.")
            msg_cura = heroi.receber_cura(pocao.cura)
            eventos.append(msg_cura)
        else:
            raise AlvoInvalidoError("Ação de turno inválida.")

        if monstro.vivo:
            dano_monstro = monstro.atacar(heroi)
            eventos.append(f"{monstro.nome} contra-atacou {heroi.nome} causando {dano_monstro} de dano! (HP Herói: {heroi.vida})")
        else:
            heroi.subir_nivel()
            eventos.append(f"{monstro.nome} foi derrotado! {heroi.nome} subiu para o nível {heroi.nivel}!")

        self.__turno += 1
        return "\n".join(eventos)

    def reiniciar_turnos(self):
        self.__turno = 1

    def salvar_jogo(self):
        os.makedirs("dados", exist_ok=True)
        with open(Batalha.ARQUIVO_PERSONAGENS, "w", encoding="utf-8") as arquivo:
            for heroi in self.__herois:
                arquivo.write(heroi.para_linha() + "\n")
        return f"{len(self.__herois)} herói(s) salvo(s) em '{Batalha.ARQUIVO_PERSONAGENS}'."

    def carregar_jogo(self):
        try:
            with open(Batalha.ARQUIVO_PERSONAGENS, "r", encoding="utf-8") as arquivo:
                novos_herois = []
                for linha in arquivo:
                    if linha.strip():
                        novos_herois.append(Heroi.de_linha(linha))
                self.__herois = novos_herois
                return f"{len(self.__herois)} herói(s) carregado(s) com sucesso!"
        except FileNotFoundError:
            return "Nenhum arquivo de salvamento encontrado ainda (primeira execução)."

    def registrar_log_batalha(self, resumo):
        os.makedirs("dados", exist_ok=True)
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        with open(Batalha.ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"[{data_hora}] {resumo}\n")

    def ler_historico_batalhas(self):
        try:
            with open(Batalha.ARQUIVO_LOG, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read().strip()
                return conteudo if conteudo else "O histórico de batalhas está vazio."
        except FileNotFoundError:
            return "Nenhuma batalha registrada até o momento."
