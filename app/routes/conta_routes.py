from fastapi import APIRouter, HTTPException
from app.crud.conta_crud import (criar_conta,listar_contas,listar_contas_por_usuario,deletar_conta)
router = APIRouter()

@router.get("/contas")
def get_contas():
    contas = listar_contas()
    return [
        {
            "id": c.id,
            "tipoConta": c.tipoConta,
            "nomeBanco": c.nomeBanco,
            "usuario_id": c.usuario.id
        }
        for c in contas
    ]

@router.post("/contas")
def create_conta(usuario_id: int, tipoConta: str, nomeBanco: str):
    conta = criar_conta(usuario_id, tipoConta, nomeBanco)

    if not conta:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return {
        "id": conta.id,
        "tipoConta": conta.tipoConta
    }

@router.get("/usuarios/{usuario_id}/contas")
def get_contas_usuario(usuario_id: int):
    contas = listar_contas_por_usuario(usuario_id)
    return [
        {
            "id": c.id,
            "tipoConta": c.tipoConta,
            "nomeBanco": c.nomeBanco
        }
        for c in contas
    ]

@router.delete("/contas/{conta_id}")
def delete_conta(conta_id: int):
    if not deletar_conta(conta_id):
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    return {"msg": "Conta deletada"}