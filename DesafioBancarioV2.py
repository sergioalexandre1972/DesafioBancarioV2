
def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito Realizado com Sucesso!")
    else:
        print("Operação falhou! O Valor Inválido.")
    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    if valor > saldo:
        print("Operação falhou! Saldo Insuficiente.")
    elif valor > limite:
        print("Operação falhou! Limite Excedido.")
    elif numero_saques >= limite_saques:
        print("Operação falhou! Número de Saques Excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print(f"Saque efetuado: R$ {valor:.2f}")
    else:
        print("Operação falhou! O Valor Inválido.")
    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n========== EXTRATO ==========")
    print("Conta Sem Movimentações Realizadas." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==============================")


def cadastrar_usuario(usuarios):
    cpf = input("Informe o CPF (Somente Números): ").strip()
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("Operação Falhou! Usuário já Cadastrado!")
        return

    nome = input("Nome completo: ").strip()
    nascimento = input("Data de nascimento (dd-mm-aaaa): ").strip()
    endereco = input("Endereço (Logradouro, Número - Bairro - Cidade/UF): ").strip()

    usuarios.append({
        "nome": nome,
        "cpf": cpf,
        "nascimento": nascimento,
        "endereco": endereco
    })
    print("Usuário Cadastrado Com Sucesso!")


def cadastrar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF: ").strip()
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("Conta Criada com Sucesso!")
        return {
            "agencia": agencia,
            "numero": numero_conta,
            "usuario": usuario,
            "saldo": 0.0,
            "extrato": "",
            "numero_saques": 0
        }
    else:
        print("Usuário não Cadastrado. Cadastro de Conta Cancelado.")


def filtrar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario
    return None


def selecionar_conta(contas):
    if not contas:
        print("Nenhuma Conta Cadastrada.")
        return None

    print("\nContas Disponíveis:\n")
    for conta in contas:
        nome = conta["usuario"]["nome"]
        print(f"Agência: {conta['agencia']}\nConta:[{conta['numero']}] \nTitular: {nome}\n")

    try:
        escolha = int(input("Digite o Número da Conta: "))
        for conta in contas:
            if conta["numero"] == escolha:
                return conta
        print("Conta não Encontrada.")
        return None
    except ValueError:
        print("Entrada Inválida.")
        return None



def main():
    AGENCIA = "0001"
    usuarios = []
    contas = []
    numero_conta = 1
    LIMITE_SAQUES = 3
    LIMITE_POR_SAQUE = 500

    menu = """
[nc] Nova Conta
[nu] Novo Usuário
[lc] Listar Contas
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
=> """

    while True:
        opcao = input(menu).strip().lower()

        if opcao == "d":
            conta = selecionar_conta(contas)
            if conta:
                valor = float(input("Valor do Depósito: "))
                conta["saldo"], conta["extrato"] = depositar(conta["saldo"], valor, conta["extrato"])

        elif opcao == "s":
            conta = selecionar_conta(contas)
            if conta:
                valor = float(input("Valor do Saque: "))
                conta["saldo"], conta["extrato"], conta["numero_saques"] = sacar(
                    saldo=conta["saldo"],
                    valor=valor,
                    extrato=conta["extrato"],
                    limite=LIMITE_POR_SAQUE,
                    numero_saques=conta["numero_saques"],
                    limite_saques=LIMITE_SAQUES
                )

        elif opcao == "e":
            conta = selecionar_conta(contas)
            if conta:
                exibir_extrato(conta["saldo"], extrato=conta["extrato"])

        elif opcao == "nu":
            cadastrar_usuario(usuarios)

        elif opcao == "nc":
            conta = cadastrar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)
                numero_conta += 1

        elif opcao == "lc":
            for conta in contas:
                print(f"\nAgência: {conta['agencia']} \nConta: {conta['numero']} \nTitular: {conta['usuario']['nome']}")

        elif opcao == "q":
            print("Encerrando o Sistema...")
            break

        else:
            print("Opção Inválida. Tente novamente.")


if __name__ == "__main__":
    main()
