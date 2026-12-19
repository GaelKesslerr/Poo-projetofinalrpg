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
    └── batalha.py           # Classe gerenciadora Batalha, classe de registro RegistroBatalha e persistência
