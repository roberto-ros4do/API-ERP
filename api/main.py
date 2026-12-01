from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from servicos import produtos as p
from servicos import movimentacoes as m
from servicos import saldo as s
from servicos import filtro as f
from servicos import schemas as sch
from servicos import erros as er
from servicos import login as l
from api import autenticacao as auth
from api import dependencias as d
from api.erros import registrarErros
from banco import Bancos
from testes.test_login import MAQUINA
from erros import registrarErros
app = FastAPI() #cria uma instancia do FasAPI
registrarErros(app) #chama a função registrarErros passando a instancia do FastAPI como parametro, para registrar os handlers de erro
Bancos()

@app.get("/produtos")
def lerProdutos(
    nome: str = "",
    valorMin: str = "",
    valorMax: str = "",
    estoqMin: str = "",
    estoqMax: str = "", #parametros que serão passados na URL que será criada pelo javascript
    #em JS com express recebemos um objeto(req.params) com os dados da URL que o parse.JSON disponibiliz, aqui nós recebemos os valores como parametros da função
    Banco = Depends(d.obterConexao)): #yield retornará a conexao e o cursor dentro de uma tupla
    conexao, cursor = Banco
    resultado = f.filtragemProdutos(
    valorMin=valorMin,
    valorMax=valorMax,
    estoqMin=estoqMin,
    estoqMax=estoqMax,
    cursor=cursor,
    n=nome
)
    resultadoLista = []
    for i in resultado:
        resultadoLista.append({
            "id": i[0],
            "nome": i[1],
            "quantidade": i[3],
            "preço": i[2]/100,
            "data": i[4].replace('/', '-'),
            "quemFez": i[5]
        })
    return resultadoLista

@app.get("/movimentacoes")
def lerMovimentacao(
    n: str = "",
   quemCad: str = "",
    idProd: str = "",
    unidMin: str = "",
    unidMax: str = "",
    valorMin: str = "",
    valorMax: str = "",
    dataInicial: str = "",
    dataUltima: str = "",
    mov = "",
    Banco = Depends(d.obterConexao)):
    conexao, cursor = Banco
    resultado = f.filtragemMov(n=n,
    quemCad=quemCad,
    idProd=idProd,
    unidMin=unidMin,
    unidMax=unidMax,
    valorMin=valorMin,
    valorMax=valorMax,
    dataInicial=dataInicial, 
    dataUltima=dataUltima, 
    cursor=cursor, 
    mov=mov)
    resultadoLista = []
    for i in resultado:
        resultadoLista.append({
            "produto": i[0],
            "idProduto": i[1],
            "tipo": i[2],
            "quantidade": i[3],
            "data": i[4],
            "quemFez": i[5],
            "valorEnvolvido": i[6]/100 if i[6] is not None else 0  
        })
    return resultadoLista

@app.get("/extrato")
def lerExtrato(quemCad: str = "", 
    tip: str = "", 
    valorMin: str = "", 
    valorMax: str = "", 
    dataInicial: str = "",
    dataUltima: str = "", 
    Banco = Depends(d.obterConexao)):
    conexao, cursor = Banco
    resultado = f.filtragemSaldo(quemCad=quemCad, 
    tip=tip, 
    valorMin=valorMin, 
    valorMax=valorMax,
    dataInicial=dataInicial, 
    dataUltima=dataUltima, 
    cursor=cursor)
    resultadoLista = []
    for i in resultado:
        resultadoLista.append({
            "valor": i[0]/100,
            "operacao": i[1],
            "quemFez": i[2],
            "data": i[3],
            "hora": i[4]
        })
    return resultadoLista

@app.post("/produtos", status_code=201)#Status 201 indica que o recurso foi criado com sucesso(se a operação for bem sucedida)
def cadastrarProduto(produto: sch.ProdutoCadastro, Banco = Depends(d.obterConexao)):
    # em JS com express recebemos um objeto(req.body) com os dados do corpo da requisição que o parse.JSON disponibiliza, aqui nós precisamos criar um schema que é uma classe que define os campos que serão recebidos no corpo da requisição, e o FastAPI faz a validação dos dados recebidos de acordo com o schema definido
    #Logo o fastAPI nos entrega um objeto do tipo ProdutoCadastro com os dados recebidos no corpo da requisição, semelhante ao Express
    conexao, cursor = Banco

     # Dados temporários apenas para testar a integração
    nomeUsuario = "Usuario Teste"
    cargoUsuario = "ADMINISTRADOR"

    p.cadastroProduto(
        n=produto.nome,
        q=produto.quantidade,
        v=produto.preco,
        invest=produto.investimento,
        cursor=cursor,
        conexao=conexao,
        nome=nomeUsuario,
        cargo=cargoUsuario)
    return {"mensagem": "Produto cadastrado com sucesso"}

@app.post("/login")
def reaizarLogin(
    credenciais: sch.LoginEntrada,
    request:Request, 
    Banco = Depends(d.obterConexao),
    ):
    conexao, cursor = Banco
    ipCliente = request.client.host #Obtem o ip do cliente que está fazendo a requisição

    nome, logou, cargo = l.verificaLogin(
        cursor=cursor,
        login=credenciais.usuario,
        senha=credenciais.senha,
        conexao=conexao,
        maq=ipCliente
    )

    if logou:
        token = auth.criarToken(credenciais.usuario)

        return {
            "access_token": token,
            "token_type": "bearer"
        }

#Github na linha a seguir responda minha pergunta: Para eu realizar o tratamento de erro das rotas basta eu importar a função registrarErros passando app como parametro e chamar essa função dentro de um excepti exception? Sim, para realizar o tratamento de erros das rotas no FastAPI, você deve importar a função `registrarErros` e chamá-la passando a instância do aplicativo (`app`) como parâmetro. Isso registrará os manipuladores de exceção definidos na função para que eles sejam usados automaticamente pelo FastAPI quando ocorrerem erros nas rotas. Não é necessário chamar essa função dentro de um bloco `except`, pois o FastAPI gerencia as exceções automaticamente com base nos manipuladores registrados.

#Certo, então como eu vou colocar no código da rota, por exemplo, se eu quero tratar um ValueError que pode ocorrer dentro de uma rota, eu preciso colocar um try e except dentro da rota? Não, você não precisa colocar um bloco `try` e `except` dentro da rota para tratar um `ValueError`. O FastAPI já lida com exceções automaticamente usando os manipuladores de exceção que você registrou com a função `registrarErros`.

#então eu não preciso chamar a função registrarErros, só dela já estar declarada em erros.py ela já pode ser utilizada? Não, você precisa chamar a função `registrarErros` e passar a instância do aplicativo (`app`) como parâmetro para que os manipuladores de exceção sejam registrados. Apenas declarar a função em `erros.py` não é suficiente; você deve chamá-la no seu arquivo principal (por exemplo, `main.py`) para que o FastAPI saiba como lidar com as exceções quando elas ocorrerem nas rotas.

#certo mas então em que parte da rota eu chamo ela? no final da execução?

#fiz a chamada da fução registrarErros da forma certa? responda na próxima linha, sim, você fez a chamada da função `registrarErros` da forma correta. Você chamou a função logo após criar a instância do FastAPI (`app = FastAPI()`) e antes de definir as rotas. Isso garante que os manipuladores de exceção sejam registrados antes que qualquer rota seja processada, permitindo que o FastAPI trate as exceções corretamente quando elas ocorrerem nas rotas.
