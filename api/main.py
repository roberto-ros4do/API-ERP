from fastapi import FastAPI
from fastapi import Depends
from fastapi.responses import JSONResponse
from servicos import produtos as p
from api import dependencias as d
from banco import Bancos
app = FastAPI()
Bancos()

@app.get("/api/v1/produtos")
def lerProdutos(Banco = Depends(d.obterConexao)): #yield retornará a conexao e o cursor dentro de uma tupla
    conexao, cursor = Banco
    resultado = p.consultaProdutos(cursor)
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