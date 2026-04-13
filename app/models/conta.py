from peewee import *
from app.models.base import BaseModel
from app.models.usuario import Usuario

class Conta(BaseModel):
    usuario = ForeignKeyField(Usuario, backref='contas', on_delete='CASCADE')
    tipoConta = CharField()
    saldoAtual = DecimalField(max_digits=15, decimal_places=2, default=0)
    nomeBanco = CharField()