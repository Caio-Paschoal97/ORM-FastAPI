from fastapi import APIRouter, HTTPException
from app.crud.usuario_crud import listar_usuarios, criar_usuario, deletar_usuario
router = APIRouter()

@router.get("/usuarios")
def get_usuarios():
    usuarios = listar_usuarios()
    return [
        {"id": u.id, "nome": u.nome, "email": u.email}
        for u in usuarios
    ]

@router.post("/usuarios")
def create_usuario(nome: str, email: str, senha: str):
    usuario = criar_usuario(nome, email, senha)
    return {"id": usuario.id, "nome": usuario.nome}

@router.delete("/usuarios/{user_id}")
def delete_usuario(user_id: int):
    if not deletar_usuario(user_id):
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return {"msg": "Usuário deletado"}