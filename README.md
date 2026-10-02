# Sabor Express

Sistema de cadastro de restaurantes que roda no terminal, feito em Python puro,
sem bibliotecas externas. Permite cadastrar restaurantes, listar todos em uma
tabela e ativar ou desativar cada um.

Projeto de estudo, desenvolvido a partir do curso "Python: crie sua primeira
aplicação", da Alura.

```
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░

1-Cadastrar restaurante
2- Listar restaurante
3- Alternar estado restaurante
4- Sair

Escolha uma Opção:
```

## O que o sistema faz

| Opção | O que acontece |
| --- | --- |
| 1 - Cadastrar restaurante | Pede o nome e a categoria e adiciona o restaurante à lista, começando como desativado |
| 2 - Listar restaurante | Mostra todos os restaurantes em uma tabela alinhada, com nome, categoria e status |
| 3 - Alternar estado restaurante | Procura o restaurante pelo nome e troca o status entre ativo e desativado |
| 4 - Sair | Encerra o programa |

Exemplo da listagem:

```
******************
Lista Restaurantes
******************

Nome do restaurante    |  Categoria                     |  Status
- Café                 |  japonesa                      |  Desativado
- Pizza                |  Italiana                      |  ativo
- Praça                |  japonesa                      |  Desativado
```

## O que o projeto mostra

- **Funções pequenas**, cada uma com uma responsabilidade e com docstring.
- **Lista de dicionários** como estrutura de dados: cada restaurante tem nome,
  categoria e status.
- **Menu interativo** com leitura de entrada do usuário.
- **Tratamento de erro**: opção que não é número ou que não existe mostra
  "Opção Inválida" e volta ao menu, sem derrubar o programa.
- **Formatação de texto** com f-strings e `ljust` para alinhar as colunas.
- **Limpeza de tela** compatível com Windows, Mac e Linux.

## Como rodar

Precisa de Python 3.12 ou mais novo. Não há nada para instalar.

```bash
git clone https://github.com/Dv-TiagoCarvalho/Sistema-Cadastro-Restaurante.git
cd Sistema-Cadastro-Restaurante
python3 app.py
```

No Windows, o último comando é `python app.py`.

## Limitações

- Os dados ficam só na memória: ao fechar o programa, os restaurantes
  cadastrados se perdem e a lista volta aos três exemplos iniciais.
- A busca para alternar o estado exige o nome exatamente como foi cadastrado,
  com as mesmas maiúsculas e minúsculas.

## Ideias de melhoria

- Salvar os restaurantes em um arquivo JSON
- Busca sem diferenciar maiúsculas de minúsculas
- Editar e excluir restaurantes
- Impedir o cadastro de nome repetido ou vazio

## Autor

Tiago Carvalho — [github.com/Dv-TiagoCarvalho](https://github.com/Dv-TiagoCarvalho)
