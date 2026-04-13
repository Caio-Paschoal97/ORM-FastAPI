from peewee import *
from datetime import datetime
from app.models.base import BaseModel

class Usuario(BaseModel):
    nome = CharField()
    email = CharField(unique=True)
    senha = CharField()
    dataCriacao = DateTimeField(default=datetime.now)