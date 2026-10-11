import sqlite3

def obterConexao():
    conexao = sqlite3.connect("./banco.db", detect_types=sqlite3.PARSE_DECLTYPES, check_same_thread=False)
    cursor = conexao.cursor()
    try:
        yield conexao, cursor
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()
