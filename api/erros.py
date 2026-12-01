from fastapi.responses import JSONResponse
import servicos.erros as er

'''
Todos os erros sãno de Exception, mas a API trata primeiro os mais específicos, depois os mais gerais.
Value Error e permission error ja possuem handlers, logo é ele que responde, já outros erros
como key error, typeerror, etc, não possuem handlers, logo caem no handler de Exception, que retorna 500. 
'''

def registrarErros(app):
    @app.exception_handler(ValueError)
    def value_error_handler(request, exc):
        if isinstance(exc, er.NaoEncontradoError): #verifica se o erro é uma instancia de NãoEncontradoError, se for, retorna 404, caso não seja, cai no else e retorna 400
            return JSONResponse(
                status_code=404,
                content={"details": str(exc)},
            )
        elif isinstance(exc, er.ConflitoError):
            return JSONResponse(
                status_code=409,
                content={"details": str(exc)},
            )
        elif isinstance(exc, er.CredenciaisInvalidasError):
            return JSONResponse(
                status_code=401,
                content={"details": str(exc)},
            )
        elif isinstance(exc, er.BloqueioError):
            return JSONResponse(
                status_code=429,
                content={"details": str(exc)},
            )
        else:
            return JSONResponse(
                status_code=400,
                content={"details": str(exc)},
            )

    @app.exception_handler(PermissionError)
    def permission_error_handler(request, exc):
        return JSONResponse(
            status_code=403,
            content={"details": str(exc)},)

    @app.exception_handler(Exception)
    def exception_handler(request, exc):
        return JSONResponse(
            status_code=500,
            content={"details": "ALGO DE ERRADO ACONTECEU"},
        )