# 💰 Sistema Bancário com Múltiplos Usuários e Contas

Este é um sistema bancário desenvolvido em Python como parte de um desafio de programação. 
A aplicação simula uma agência bancária única (0001) com múltiplos usuários e contas associadas, 
permitindo realizar operações como depósito, saque, extrato, cadastro de usuários e contas.

## 🚀 Funcionalidades

- **[d] Depositar:** Seleciona uma conta e realiza um depósito com valor positivo. 
  O número da conta e o número da agência (0001) são exibidos durante a operação.

- **[s] Sacar:** Seleciona uma conta e permite até 3 saques diários de no máximo R$ 500,00 cada.

- **[e] Extrato:** Exibe o extrato e o saldo atual de uma conta específica, além do número da conta e da agência.

- **[nu] Novo Usuário:** Cadastra um novo cliente único por CPF.

- **[nc] Nova Conta:** Cria uma nova conta bancária associada a um cliente já cadastrado.

- **[lc] Listar Contas:** Lista todas as contas criadas, mostrando o número da conta (igual ao número real), nome do titular e o número da agência (0001).

- **[q] Sair:** Encerra o programa.

## 🧠 Regras de Negócio

### 🔸 Depósito
- Permitido apenas para valores positivos.
- Atualiza o saldo e registra o extrato da conta selecionada.
- Durante a operação, são exibidos o número da conta e o número da agência.

### 🔸 Saque
- Cada conta permite até **3 saques diários**.
- Cada saque deve ser de no máximo **R$ 500,00**.
- Verifica saldo suficiente antes de autorizar o saque.
- Atualiza o saldo e registra o extrato da conta.

### 🔸 Extrato
- Exibe todas as movimentações (depósitos e saques) de uma conta específica.
- Exibe o saldo formatado em `R$ xxx.xx`.
- Também exibe o número da conta e da agência.
- Se não houver movimentações, exibe: `Não foram realizadas movimentações.`

### 🔸 Cadastro de Usuários
- Cada usuário possui: nome, CPF (único), data de nascimento e endereço.
- Não é permitido cadastrar dois usuários com o mesmo CPF.
- Todos os usuários pertencem à agência única `0001`.

### 🔸 Cadastro de Contas
- Cada conta possui: número da conta (sequencial iniciando em 1), agência fixa (`0001`), usuário associado, saldo, extrato e contagem de saques.
- Um usuário pode ter várias contas, mas cada conta pertence a apenas um usuário.
- O número da conta exibido nas operações e no menu de seleção é igual ao número real da conta.

### 🔸 Seleção de Conta
- Sempre que uma operação financeira é solicitada, o sistema pede que o usuário escolha em qual conta deseja operar.
- O número usado para selecionar a conta é o mesmo número real da conta (não é índice de lista).

## 🛠 Tecnologias

- Linguagem: Python 3.x
- Execução: Terminal (modo interativo)
- Organização: Separação de funções, uso de argumentos posicionais e nomeados conforme boas práticas.

## 📎 Observações

- O sistema utiliza apenas uma agência bancária (`0001`), portanto não há necessidade de armazenar esse dado no cadastro do cliente — ele aparece nas operações e na listagem de contas.
- O foco do projeto é o uso de funções e manipulação de estruturas como listas e dicionários para simular um sistema bancário básico.

---

### 👤 Autor

Sérgio Alexandre Silva  
Desenvolvedor em formação — Desafio de sistema bancário com Python
