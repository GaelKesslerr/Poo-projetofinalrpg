# SOBRE O PROJETO

## Este projeto consiste no desenvolvimento de um sistema de RPG utilizando Python e os conceitos de Programação Orientada a Objetos (POO).

O sistema representa personagens e monstros de um universo de fantasia, permitindo explorar características, ataques e habilidades especiais de cada tipo.

# OBJETIVO

O objetivo do projeto é aplicar conceitos como herança, polimorfismo e reutilização de código, criando diferentes classes de personagens e monstros com características e comportamentos próprios.

# Classes

## Cada classe é separada por nível, vida(aka HP), ataque, defesa e reino.

# Herói

Representa o personagem principal

## Guerreiro

Representa o personagem especializado em combate corpo a corpo

## Mago

Representa o personagem que utiliza mana e habilidades mágicas.

## Arqueiro

Representa o personagem especializado em combate a longa distância, permitindo a causa de danos críticos

# Montros!

Os inimigos do jogo, personagens com quem os heróis devem lutar contra.

## Golem

São enormes estátuas de sencientes de material rochoso, sua habilidade sendo sua grande resistência temporária contra grandes ataques

## Mortos-vivos

São criaturas amaldiçoadas que voltaram da vida pós morte, contém habilidades especiais.

# Tecnologias utilizadas.

>Python
>GIT e GITHUB
>Programação Orientada a Objetos

# Estrutura do projeto

main.py — programa principal e testes.

modelos/ — classes e modelos do RPG.

docs/ — documentação e diagrama de classes.

# Créditos
## integrantes:
Ana Raquel Marinho de Araújo

Antonio Hécules

Nathiara Santos

Lucynara Fernandes 

# Projeto Final de POO — Sistema de RPG

Sistema de batalhas por turnos em universo de fantasia desenvolvido em Python aplicando todos os pilares da Programação Orientada a Objetos (Abstração, Encapsulamento, Herança e Polimorfismo), além de tratamento de exceções personalizadas e persistência em arquivos de texto.

## Integrantes da Equipe
- Ana Raquel Marinho de Araújo
- Antonio Hércules
- Lucynara Fernandes Pereira
- Nathiara Santos

## Estrutura do Projeto
```text
Poo-projetofinalrpg/
├── main.py                  # Menu interativo no terminal e tratamento de exceções
├── README.md                # Documentação completa do projeto
├── dados/
│   ├── personagens.txt      # Salvamento e carregamento dos heróis
│   └── log_batalhas.txt     # Histórico acumulado de batalhas
├── docs/
│   ├── Diagrama.drawio      # Arquivo editável do diagrama UML
│   └── Diagrama.drawio.png  # Imagem do diagrama de classes
├── excecoes/
│   └── erros.py             # Hierarquia de exceções personalizadas
└── modelos/
    ├── interfaces.py        # Contratos Curavel e Equipavel
    ├── itens.py             # Classes de apoio Arma e Pocao
    ├── personagens.py       # Classe base abstrata Personagem
    ├── herois.py            # Heroi, Guerreiro, Mago e Arqueiro
    ├── monstros.py          # Monstro, Golem e MortoVivo
    └── batalha.py           # Classe gerenciadora Batalha e persistência
