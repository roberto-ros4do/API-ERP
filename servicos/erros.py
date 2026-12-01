#exceções próprias do sistema
"""
NaoEncontradoError é uma classe que herda Caracteristicas de ValueError, que por sua vez herda 
caracteristicas de Exception. Podemos usar o exemplo de uma Classe veículo, e duas classes:
carro e moto, que herdam caracteristicas de veículo, e por suas vez outras classes modeloCarro e 
modeloMoto, que herdam caracteristicas de carro e moto, respectivamente.
É a mesma coisa com as exceções, Exception é a classe pai de ValueError, enquanto ValueError é a classe pai de NaoEncontradoError.
Basicamente a lógica é: a classe NaoEncontradoError é uma subclasse de ValueError e, consequentemente, também é uma subclasse de Exception
e uma instancia de NaoEncontradoError é um ValueError e um Exception
Assim como um modeloCarro é um carro e um veículo, e um modeloMoto é uma moto e um veículo, ou seja
O nome disso é herança, e uma classe que possui herança de outra é chamada de subclasse
"""

        #Classe Filha       #Classe pai
class NaoEncontradoError(ValueError): #404 - o item pedido não existe
    pass #pass significa que você não está adicionando nenhuma implementação naquele bloco.

class ConflitoError(ValueError): #409 - conflita com algo que já existe
    pass

class CredenciaisInvalidasError(ValueError): #401 - login ou senha incorretos
    pass


class BloqueioError(ValueError): #429 - tentativas de login esgotadas
    pass