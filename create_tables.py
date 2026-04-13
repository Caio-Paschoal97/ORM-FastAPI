from app.core.database import db
from app.models import Usuario, Conta, Conexao, Metrica, Categoria, Transacao

def criar_tabelas():
    db.connect()
    db.create_tables([
        Usuario,
        Conta,
        Conexao,
        Metrica,
        Categoria,
        Transacao
    ], safe=True)
    db.close()
    print("Tabelas criadas com sucesso!")

if __name__ == "__main__":
    criar_tabelas()