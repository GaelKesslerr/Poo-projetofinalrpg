from modelos.personagens import Personagem
from modelos.herois import Guerreiro, Mago, Arqueiro
from modelos.monstros import Monstro
from modelos.interfaces import Curavel, Equipavel
from modelos.itens import Arma, Pocao
from modelos.batalha import Batalha
from excecoes.erros import (
    PersonagemMortoError,
    ManaInsuficienteError,
    ArmaInvalidaError,
    AlvoInvalidoError,
    RPGError,
)


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida! Digite um número inteiro.")


def exibir_menu():
    print("\n================ RPG POO - MENU PRINCIPAL ================")
    print("1 - Criar herói")
    print("2 - Listar heróis do grupo")
    print("3 - Iniciar batalha contra monstro aleatório")
    print("4 - Usar poção de cura em um herói")
    print("5 - Equipar / Desequipar arma")
    print("6 - Salvar jogo (personagens.txt)")
    print("7 - Carregar jogo (personagens.txt)")
    print("8 - Ver histórico de batalhas (log_batalhas.txt)")
    print("0 - Sair")
    print("==========================================================")


def escolher_heroi(batalha):
    herois = batalha.herois
    if not herois:
        raise AlvoInvalidoError("Nenhum herói cadastrado no grupo.")
    for idx, h in enumerate(herois, start=1):
        print(f"{idx} - {h}")
    escolha = ler_inteiro("Escolha o número do herói: ") - 1
    return batalha.buscar_heroi(escolha)


def criar_novo_heroi(batalha):
    print("\nClasses disponíveis: 1 - Guerreiro | 2 - Mago | 3 - Arqueiro")
    classe = ler_inteiro("Escolha a classe: ")
    nome = input("Nome do herói: ")
    reino = input("Reino de origem: ") or "Avalon"

    if classe == 1:
        heroi = Guerreiro.criar_guerreiro(nome, reino)
    elif classe == 2:
        heroi = Mago(nome, 1, 90, 32, 8, reino, 100)
    elif classe == 3:
        heroi = Arqueiro(nome, 1, 100, 26, 10, reino, 35)
    else:
        raise AlvoInvalidoError("Opção de classe inválida.")

    print(batalha.adicionar_heroi(heroi))


def iniciar_batalha(batalha):
    heroi = escolher_heroi(batalha)
    monstro = Monstro.aleatorio()
    batalha.reiniciar_turnos()
    pocao_padrao = Pocao("Poção de Vida Média", 35)

    print(f"\nUm {monstro.__class__.__name__} selvagem apareceu: {monstro}")

    while heroi.vivo and monstro.vivo:
        print("\nAções de turno: [1] Atacar  [2] Habilidade Especial  [3] Usar Poção  [0] Fugir")
        op = ler_inteiro("Sua escolha: ")
        if op == 0:
            print(f"{heroi.nome} fugiu da batalha!")
            batalha.registrar_log_batalha(heroi.nome, monstro.nome, f"{heroi.nome} (Fugiu)")
            return

        mapa_acoes = {1: "atacar", 2: "habilidade", 3: "pocao"}
        acao = mapa_acoes.get(op)
        if not acao:
            print("Ação inválida!")
            continue

        try:
            resultado = batalha.executar_turno(heroi, monstro, acao=acao, pocao=pocao_padrao)
        except ManaInsuficienteError as erro:
            print(f"[Sem Mana] {erro} (Faltam {erro.necessario - erro.atual} de mana)")
        except RPGError as erro:
            print(f"[Erro na Batalha] {erro}")
        else:
            print(resultado)

    vencedor = heroi.nome if heroi.vivo else monstro.nome
    registro = batalha.registrar_log_batalha(heroi.nome, monstro.nome, vencedor)
    print(f"\nFim do combate! {registro}")


def gerenciar_equipamento(batalha):
    heroi = escolher_heroi(batalha)
    if not isinstance(heroi, Equipavel):
        raise ArmaInvalidaError("Nenhuma", f"A classe {heroi.__class__.__name__} não implementa Equipavel.")

    print("1 - Equipar nova arma | 2 - Desequipar arma atual")
    op = ler_inteiro("Escolha: ")
    if op == 1:
        nome_arma = input("Nome da arma: ")
        bonus = ler_inteiro("Bônus de ataque: ")
        tipo = heroi.__class__.__name__
        arma = Arma(nome_arma, bonus, tipo)
        print(heroi.equipar(arma))
    elif op == 2:
        print(heroi.desequipar())
    else:
        print("Opção inválida.")


def main():
    # Garante que Personagem não pode ser instanciada diretamente (Classe Abstrata)
    try:
        Personagem("Teste", 1, 100, 10, 10)
    except TypeError:
        pass

    batalha = Batalha()
    batalha.adicionar_heroi(Guerreiro("Arthas", 5, 120, 30, 15, "Lordaeron", "Espada"))
    batalha.adicionar_heroi(Mago("Merlin", 4, 80, 35, 8, "Avalon", 100))
    batalha.adicionar_heroi(Arqueiro("Legolas", 5, 90, 25, 10, "Floresta", 40))

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                criar_novo_heroi(batalha)
            elif opcao == "2":
                print("\n--- GRUPO DE HERÓIS ---")
                for h in batalha.herois:
                    print(h)
                    print("  ->", h.habilidade_especial())
            elif opcao == "3":
                iniciar_batalha(batalha)
            elif opcao == "4":
                heroi = escolher_heroi(batalha)
                if isinstance(heroi, Curavel):
                    print(heroi.receber_cura(30))
            elif opcao == "5":
                gerenciar_equipamento(batalha)
            elif opcao == "6":
                print(batalha.salvar_jogo())
            elif opcao == "7":
                print(batalha.carregar_jogo())
            elif opcao == "8":
                print("\n--- HISTÓRICO DE BATALHAS ---")
                print(batalha.ler_historico_batalhas())
            elif opcao == "0":
                print("Encerrando o RPG. Até a próxima aventura!")
                break
            else:
                print("Opção inválida! Tente novamente.")
        except PersonagemMortoError as erro:
            print(f"Ação bloqueada: {erro}")
        except ManaInsuficienteError as erro:
            print(f"Magia falhou: {erro}")
        except ArmaInvalidaError as erro:
            print(f"Equipamento recusado: {erro}")
        except AlvoInvalidoError as erro:
            print(f"Seleção inválida: {erro}")
        except ValueError as erro:
            print(f"Valor inválido: {erro}")
        except RPGError as erro:
            print(f"Erro no jogo: {erro}")
        finally:
            print("(Operação concluída)")


if __name__ == "__main__":
    main()
