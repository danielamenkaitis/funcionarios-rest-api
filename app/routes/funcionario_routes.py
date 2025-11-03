
from fastapi import APIRouter

from app.models.funcionario import Funcionario
from app.services.funcionario_service import adicionar, atualizar, buscar, deletar, listar_todos


router = APIRouter()


@router.get("/{id}")
def listar_funcionario(id: int):  
    resultado = buscar(id)

    if resultado: 
        return { "mensagem": "Dados do colaborador", "funcionarios": resultado }
    
    return {"mensagem": f"Funcionário com id {id} não encontrado."}
    

@router.get("/")
def listar_todos_funcionario(): #Recebe parâmetro id, c[odigo do id que está sendo buscado
     
    resultado = listar_todos()

    if resultado: 
        return { "mensagem": "Dados dos colaboradores", "funcionarios": resultado }
    
    return {"mensagem": f"Funcionários não encontrado."}
    


@router.post("/")
def adicionar_funcionario(funcionario: Funcionario):# POST: Adicionar funcionário
    resultado = adicionar(funcionario)
    
    if resultado: 
        (id, ) = resultado[0]
        return {"mensagem: Colaborador inserido com sucesso, id: ": id}

    return {"mensagem: Erro ao tentar inserir colaborador, id: ": funcionario.nome}
    
    


@router.put("/{id}")
def atualizar_funcionario(id: int, funcionario: Funcionario):# POST: Adicionar funcionário
    linhas_afetadas = atualizar(id, funcionario)
     
    if linhas_afetadas > 0: 
        return {"mensagem": "Funcionário(a) atualizado(a) com sucesso", "id": id}
        
    return {"mensagem": "Funcionairo não encontrado","id": id}



@router.delete("/{id}")
def apaga_funcionario(id: int):# POST: Deletar funcionário
    
    resultado = deletar(id)

    if resultado: 
        return { "mensagem": "Funcionário excluído com sucesso","id": id}
    
    return { "mensagem": "Erro ao excluir funcionário","id": id}
