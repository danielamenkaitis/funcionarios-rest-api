
import psycopg2


def connect():
    connection = psycopg2.connect(dbname="empresa", user="ahfneto", password="", host="localhost")
    return connection

#Executa comandos SQL que não retornam dados
def executeCommand(sql):
    try:
        print(sql)
        connection = connect()
        command = connection.cursor()
        command.execute(sql)
        connection.commit()  # <- ESSENCIAL! Usa commit() para salvar as alterações no banco 
        linhas_afetadas = command.rowcount
        command.close()
        connection.close()
        return linhas_afetadas
    except Exception as ex:
        print(f"\033[91mErro: {ex} ao executar comando: {sql}\033[0m")
        return False 

#Executa comandos SQL que retornam dados como exemplo select   
def executeResult(sql):
    try:
        print(sql)
        connection = connect()
        command = connection.cursor()
        command.execute(sql)
        result = command.fetchall() # Retorna todos os registros da tabela, conforme a query
        connection.commit()  # <- ESSENCIAL!
        command.close()
        connection.close()
        return result
    except Exception as ex:
        print(f"\033[91mErro: {ex} ao executar comando: {sql}\033[0m")
        return []