# class Carro:
#     def __init__(self):
#         self.color = "preto"
#         self.model = "toyota supra mk4"
#         self.year = "1994"
#         self.engine = "2JZ-GTE"
#         self.speed = 0

#     def acelerar(self):
#         self.speed += 10

# carro1 = Carro()
# carro1.acelerar()
# print(f"Cor: {carro1.color}")
# print(f"Modelo: {carro1.model}")
# print(f"Ano: {carro1.year}")
# print(f"Motor: {carro1.engine}")
# print(f"Velocidade: {carro1.speed}")

# class Carro:
#     def __init__(self, modelo, cor, velocidade):
#         self.cor = cor
#         self.modelo = modelo
#         self.velocidade = velocidade

#     def acelerar(self):
#         self.velocidade += 10

# carro2 = Carro("toyota supra mk5", "vermelho", 20)
# print(f"Modelo: {carro2.modelo}")
# print(f"Cor: {carro2.cor}")
# print(f"Velocidade: {carro2.velocidade}")


# class Livro:
#     def __init__(self):
#         self.title = input("Digite o título do livro: ")
#         self.author = input("Digite o(a) autor(a) do livro: ")
#         self.yearRelease = int(input("Digite o ano em que a obra foi publicada: "))
#         self.editions = 1

#     def newEditions(self):
#         self.editions += 1

# livro = Livro()
# livro.newEditions()
# print(f"Título do livro: {livro.title}: ")
# print(f"Autor(a): {livro.author}")
# print(f"Ano de publicação: {livro.yearRelease}")
# print(f"Edições publicadas: {livro.editions}")



# class ContaBancaria():
#     def __init__(self, titular, saldo = 0):
#         self.titular = titular
#         self.saldo = saldo

#     def depositar(self, valor):
#         self.saldo += valor
#         print(f"Depósito de R${valor} realizado.")

#     def sacar(self, valor):
#         if valor > self.saldo:
#             print("Saldo insuficiente.")
#         else:
#             self.saldo -= valor
#             print(f"Saque de R${valor} realizado.")

#     def exibirSaldo(self):
#         print(f"Titular: {self.titular} | Saldo: R${self.saldo}")

class Livro():
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def exibirInformacoes(self):
        print(f"Título: {self.titulo} | Autor(a): {self.autor}")

livro = Livro()
print(livro.exibirInformacoes)