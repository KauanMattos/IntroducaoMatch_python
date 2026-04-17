# 🐍 Exemplos de Match Case em Python

Este repositório contém exemplos práticos do uso da estrutura `match case` em Python, uma alternativa moderna ao uso de múltiplos `if/elif`.

## 📚 Sobre o projeto

O objetivo deste projeto é demonstrar, de forma simples e prática, como utilizar o `match case` para criar menus interativos e organizar melhor a lógica de decisão em programas Python.

Os exemplos simulam situações comuns, como:

* Calculadora básica
* Menu de opções
* Seleção de ações com base na escolha do usuário

## 🚀 O que é `match case`?

O `match case` foi introduzido no Python 3.10 e funciona de forma semelhante ao `switch case` de outras linguagens.

Ele permite comparar valores de forma mais limpa e legível:

```python
match opcao:
    case 1:
        print("Opção 1 selecionada")
    case 2:
        print("Opção 2 selecionada")
    case _:
        print("Opção inválida")
```

## 💡 Exemplos incluídos

### 🔢 Calculadora simples

Um menu que permite:

* Somar
* Subtrair
* Multiplicar
* Dividir

Utilizando `match case` para selecionar a operação.

### 📋 Menu interativo

Simulação de um sistema onde o usuário escolhe uma opção e o programa executa uma ação correspondente.

## 🛠️ Tecnologias utilizadas

* Python 3.10+

## ▶️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/KauanMattos/IntroducaoMatch_python.git
```

2. Acesse a pasta:

```bash
cd IntroducaoMatch_py
```

3. Execute o arquivo:

```bash
python exemplo1_match.py
```

## 🎯 Objetivo de aprendizado

Este projeto foi criado com foco em:

* Praticar lógica de programação
* Aprender novas estruturas do Python
* Escrever código mais limpo e organizado

## 📌 Observação

Certifique-se de estar usando Python 3.10 ou superior, pois versões anteriores não suportam `match case`.

---

Feito para estudo e prática 🚀
