class Quarto:

    def __init__(self,numero,tipo,valor,disponivel):
        self.__numero = numero
        self.__tipo = tipo
        self.__valor = valor
        self.__disponivel = disponivel

    def exibir_detalhes(self):
        print(f'Quarto número: {self.__numero}')
        print(f'Tipo:{self.__tipo}')
        print(f'Preço:{self.__valor}')
        if self.__disponivel == True:
            print(f'disponivel: disponivel')
        else:
            print(f'disponivel: Não')
        print('')
    def reservar(self):
        if self.__disponivel == True:
            self.__disponivel = False
            print('Reserva efeuada com sucesso!')
        else:
            print('Não foi possivel reservar , quarto ocupado .')
    
    def liberar(self):
        if self.__disponivel == False:
            self.__disponivel = True
            print('Quarto liberado')
        else:
            print('Quarto não liberado')

    def alterar_preco(self,valor):
        if self.__valor <= 0:
            print('Valor invalido!')
        else:
            self.__valor = valor