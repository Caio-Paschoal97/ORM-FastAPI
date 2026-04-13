from peewee import *
from app.models.base import BaseModel
from app.models.usuario import Usuario

class Conexao(BaseModel):
    usuario = ForeignKeyField(Usuario, backref='conexoes', on_delete='CASCADE')
    accessToken = CharField()
    refreshToken = CharField()
    provider = CharField()
    dataExpiracao = DateTimeField()