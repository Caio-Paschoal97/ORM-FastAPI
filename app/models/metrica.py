from peewee import *
from app.models.base import BaseModel
from app.models.usuario import Usuario

class Metrica(BaseModel):
    usuario = ForeignKeyField(Usuario, backref='metricas', on_delete='CASCADE')
    periodo = CharField()
    gastoTotal = DecimalField(max_digits=15, decimal_places=2, default=0)
    receitaTotal = DecimalField(max_digits=15, decimal_places=2, default=0)
    roi = DecimalField(max_digits=15, decimal_places=2, default=0)