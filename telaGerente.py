import random
import getpass
import csv
from conta import Conta

def escreveArquivo(agencia, numero, titular, saldo, senha):
    with open('contas.csv','a', newline='') as csvfile:
        escritor = csv.writer(csvfile, delimiter=',')
        escritor.writerow([agencia, numero, titular, saldo, senha])

# FORMULÁRIO PARA CRIAÇÃO DE CONTA
while(True):
    print("### CADASTRO DE CONTA BANCÁRIA ###\nDigite os dados necessários:")
    agencia = int(input("Número da agência: "))
    conta = random.randint(10000, 99999)
    titular = input("Nome completo do cliente: ")
    saldo = float(input("Saldo inicial: "))
    senha = getpass.getpass("Solicite uma nova senha:")
    escreveArquivo(agencia, conta, titular, saldo, senha)
    novaConta = Conta(agencia, conta, titular, saldo, senha)
    print(f'Conta cadastrada com sucesso!\n Número da conta {novaConta.numero}\n')

