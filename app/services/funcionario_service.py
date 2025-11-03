
from app.database.db import executeResult, executeCommand
from app.models.funcionario import Funcionario


def trataFunc(lista):
    return [Funcionario(*item) for item in lista] if lista else []
 
def buscar(id: int):
    sql = f"SELECT id, nome, cargo, salario, data_contratacao FROM funcionarios WHERE id = {id}"
    return trataFunc(executeResult(sql))

def listar_todos(): #Recebe parâmetro id, c[odigo do id que está sendo buscado
    sql = f"SELECT id, nome, cargo, salario, data_contratacao FROM funcionarios"#montagem da consulta SQL
    resultado = executeResult(sql)#chamada da funcao que executa SQL no DB e retorna resultado lista tupla
    return trataFunc(resultado)

def adicionar(funcionario: Funcionario):# POST: Adicionar funcionário
    sql = f"""INSERT INTO funcionarios (nome, cargo, salario, data_contratacao) 
            VALUES ('{funcionario.nome}', '{funcionario.cargo}', '{funcionario.salario}', '{funcionario.data_contratacao}') RETURNING id;"""
    resultado = executeResult(sql)
    return resultado

def atualizar(id: int, funcionario: Funcionario):
    sql = f"UPDATE funcionarios SET nome = '{funcionario.nome}', cargo = '{funcionario.cargo}', salario = '{funcionario.salario}' WHERE id ={id}"
    return executeCommand(sql)

def deletar(id: int):# POST: Deletar funcionário
    sql = f"DELETE FROM funcionarios WHERE id = {id};"
    return  executeCommand(sql)
 








