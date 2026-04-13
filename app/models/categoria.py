from peewee import *
from app.models.base import BaseModel

class Categoria(BaseModel):
    nome = CharField()