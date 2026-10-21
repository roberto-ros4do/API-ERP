from fastapi import FastAPI
from fastapi import Depends
from fastapi.responses import JSONResponse
from servicos import produtos as p
from servicos import movimentacoes as m
from servicos import saldo as s
from servicos import erros as er
from api import dependencias as d
from api.erros import registrarErros
from banco import Bancos
from servicos import filtro as f
app = FastAPI()
registrarErros(app)
Bancos()

@app.get("/produtos")
def lerProdutos(
    nome: str = "",
    valorMin: str = "",
    valorMax: str = "",
    estoqMin: str = "",
    estoqMax: str = "", #parametros que serão passados na URL que será criada pelo javascript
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
