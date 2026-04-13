from app.models.usuario import Usuario

def criar_usuario(nome, email, senha):
    return Usuario.create(
        nome=nome,
        email=email,
        senha=senha
    )

def listar_usuarios():
    return Usuario.select()

def buscar_usuario(user_id):
    return Usuario.get_or_none(Usuario.id == user_id)

def deletar_usuario(user_id):
    usuario = Usuario.get_or_none(Usuario.id == user_id)
    if usuario:
        usuario.delete_instance()
        return True
    return False