import jwt
from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
from dotenv import load_dotenv

RAIZ_PROJETO = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ_PROJETO / ".env")

CHAVE_SECRETA = os.environ["JWT_SECRET_KEY"]
ALGORITMO = "HS256"

def criarToken(identificador: str):
    expiracao = datetime.now(timezone.utc) + timedelta(minutes=30) #define o tempo de expiração do token, nesse caso 30 minutos

    payload = { #os dados que estarão no token
        "sub": identificador,
        "exp": expiracao
    }


    token = jwt.encode(payload, CHAVE_SECRETA, algorithm=ALGORITMO)#gera o token
    """
    A assinatura é calculada utilizando a chave secreta e o conteúdo do token(payload e header). 
    Se alguém modificar esse conteúdo, a assinatura original não corresponderá mais aos dados 
    apresentados.
    """
    return token

def validarToken(token: str):
    payload = jwt.decode(token,
    CHAVE_SECRETA, 
    algorithms=[ALGORITMO],
    options={"require": ["exp", "sub"]}) #valida o token, se estiver expirado ou inválido, dispara uma exceção
    return payload