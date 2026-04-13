from peewee import *
from datetime import datetime
from app.models.base import BaseModel
from app.models.conta import Conta
from app.models.categoria import Categoria

class Transacao(BaseModel):
    conta = ForeignKeyField(Conta, backref='transacoes', on_delete='CASCADE')
    categoria = ForeignKeyField(Categoria, backref='transacoes', null=True, on_delete='SET NULL')
    valor = DecimalField(max_digits=15, decimal_places=2)
    tipo = CharField()
    data = DateTimeField(default=datetime.now)
    descricao = TextField(null=True)