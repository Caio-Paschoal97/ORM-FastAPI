from app.models.conta import Conta
from app.models.usuario import Usuario

def criar_conta(usuario_id, tipoConta, nomeBanco):
    usuario = Usuario.get_or_none(Usuario.id == usuario_id)
    
    if not usuario:
        return None

    return Conta.create(
        usuario=usuario,
        tipoConta=tipoConta,
        nomeBanco=nomeBanco
    )

def listar_contas():
    return Conta.select()

def listar_contas_por_usuario(usuario_id):
    return Conta.select().where(Conta.usuario == usuario_id)

def deletar_conta(conta_id):
    conta = Conta.get_or_none(Conta.id == conta_id)
    if conta:
        conta.delete_instance()
        return True
    return False