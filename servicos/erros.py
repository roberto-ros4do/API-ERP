#exceções próprias do sistema
#todas herdam de ValueError, então quem já trata ValueError continua funcionando
#a API usa a classe de cada uma para escolher o status HTTP da resposta
'''
EX: ValueError, PermissionError, etc: essas exceções são Classes já existentes no Python, mas podem ser usadas para criar exceções próprias do sistema, como as abaixo.
logo criar uma classe nova é criar um novo tipo de exceção, que pode ser usada para tratar erros específicos do sistema.
'''
'''
O handler de ValueError funciona como a regra geral: todo erro de regra de negócio 
cai nele, retornando erro 400. As classes novas são as exceções à regra, os poucos casos que precisam de outro status.
'''
#Basicament fala NaoEncontradoError é um novo tipo de erro e ele é um ValueError(ou seja, herda de ValueError)
class NaoEncontradoError(ValueError): #404 - o item pedido não existe
    pass

class ConflitoError(ValueError): #409 - conflita com algo que já existe
    pass

class CredenciaisInvalidasError(ValueError): #401 - login ou senha incorretos
    pass

class BloqueioError(ValueError): #429 - tentativas de login esgotadas
    pass