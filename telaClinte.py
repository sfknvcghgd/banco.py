import getpass
import csv
from conta import Conta

# INICIALIZAÇÃO DE VARIÁVEIS
contas = []
agencia = int(input("Digite a agência: "))
numero_conta = int(input("Digite sua conta corrente: "))
senha = getpass.getpass("Digite a senha: ")
contaEncontrada = None
acesso_liberado = False

def lerArquivo():
    with open('contas.csv', newline = '', encoding = 'utf-8', errors = 'ignore') as lerContas:
        leitor = csv.reader(lerContas, delimiter = ',')
        for linha in leitor:
            conta = Conta(int(linha[0]), int(linha[1]),linha[2],float(linha[3]), linha[4])
            contas.append(conta)

def encontrarContaCorrente():
    global contaEncontrada
    for conta in contas:
        if numero_conta == conta.numero:
            contaEncontrada = Conta(conta.agencia, conta.numero, conta.titular, conta.saldo, conta.senha)

def verificarAcesso():
    global contaEncontrada
    global acesso_liberado
    if contaEncontrada == None: # verifica se a conta é Nula (inexistente)
        print("Dados incorretos")
    else:
        # Verificar se o usuário digitou a senha e agência corretamente
        if senha == contaEncontrada.senha and agencia == contaEncontrada.agencia:
            acesso_liberado = True
            print("Acesso liberado")
        else:
            print("Dados incorretos")

lerArquivo()
encontrarContaCorrente()
verificarAcesso()

# liberar o acesso ao menu de transações (extrato, pix, etc)

import getpass
import csv
from conta import Conta

contas = []
with open('contas.csv', newline = '', encoding = 'utf-8', errors = 'ignore') as lerContas:
    leitor = csv.reader(lerContas, delimiter = ',')
    for linha in leitor:
        conta = Conta(int(linha[0]), int(linha[1]),linha[2],float(linha[3]), linha[4])
        contas.append(conta)


agencia = int(input("Digite a agência: "))
numero_conta = int(input("Digite sua conta corrente: "))
senha = getpass.getpass("Digite a senha: ")

# Encontrar a conta corrente na lista de contas
contaEncontrada = None
for conta in contas:
    if numero_conta == conta.numero:
        contaEncontrada = Conta(conta.agencia, conta.numero, conta.titular, conta.saldo, conta.senha)

if contaEncontrada == None: # verifica se a conta é Nula (inexistente)
    print("Dados incorretos")
else:
    # Verificar se o usuário digitou a senha e agência corretamente
    if senha == contaEncontrada.senha and agencia == contaEncontrada.agencia:
        print("Acesso liberado")
    else:
        print("Dados incorretos")

def procurarConta(numero):
    for conta in contas:
        if numero ==  conta.numero:
            return conta

lerArquivo9()
encontrarContaConta()
verificaAcesso()

# Criar função para verificação de login

if acesso_liberado == True :
    while (True):
        print('1 - Extrato')
        print('2 - Saque')
        print('3 - Depósito')
        print('4 - Pix')
        transacao = int(input("Digite a opção"))
        if transacao == 1:
            print(f"O saldo da  conta é {contaEncontrada.extrato()}")
        elif transacao == 2:
            valor = float(input('Digite o valor do saque:'))
            if contaEncontrada.saque(valor):
                print('Saque efetuado com sucesso!')
            else:
                print("Saque negado. Consulte seu extrato!")
        elif transacao == 3:
            valor = float(input('Digite o valor do depósito;'))
            if contaEncontrada.deposito(valor):
                print(f'Deposito efetuado de :'{valor}'efetuado com sucesso')
            else:
                print('Não foi possivel efetuar o depósito')
        elif transacao == 4:
            valor = float(input('Digite o valor do Pix:'))
            conta = int(input('Digite o numero da conta que você deseja transferir:'))
            conta_destino = procurarConta(conta)
        if contaDestino != None:
            contaEncontrada,pix(valor, cpntaDestino)
            print('Pix realiaado!')
        else:
            print("Opção inválida")

