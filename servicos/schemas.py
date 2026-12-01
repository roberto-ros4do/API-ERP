from pydantic import BaseModel, Field
'''
Base model é uma classe do pydantic que serve como base para a criação de modelos de dados,
ou seja, ela é uma classe que serve para validar os dados que serão recebidos e enviados, é
através dela o fastAPI recebe e interpreta os dados recebidos pelo JSON,

A diferença entre uma subclasse de BaseModel e uma classe qualquer com atributos de criação através do __init__
é que um atributo que espera INT e na criação da instancia recebe uma str, a classe qualquer permite,
já o baseModel dispara um erro, e através da classe qualquer o FastAPI não consegue interpretar os dados recebidos através de JSON
'''

    #Classe filha       #Classe pai
class ProdutoCadastro(BaseModel):
    nome: str
    quantidade: int = Field(gt=0)#Valor esperado maior que 0
    preco: float = Field(ge=0)#Valor esperado maior ou igual a 0
    investimento: float = Field(ge=0)#Valor esperado maior ou igual a 0
    '''
    OBS: na função de cadastro os parametros de quantidade, preço e investimento são transformados em INT,
    logo aqui na declaração da classe, quem está como int ou float poderia estar como str 
    '''
    '''
    OBS: assim como na rota de GET que na função declaramos o tipo que esperamos de algum parametro
    EX: nome: str='', esta classe será usada da mesma forma para validar o TIPO do dado que será recebido
    dessa forma: produto: ProdutoCadastro, porque assim como o ProdutoCadastro os tipos int, float, str, etc são classes em python,
    então quando declaramos produto: ProdutoCadastro, estamos dizendo que o produto é um dado do tipo ProdutoCadastro, assim
    como quando declaramos nome: str, estamos dizendo que o nome é um dado do tipo str
    '''

class LoginEntrada(BaseModel):
    usuario: str
    senha: str
