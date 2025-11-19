import mysql.connector
from pymongo import MongoClient
from src.utils.config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB, MONGO_URI, MONGO_DBNAME

def migrate():
    # conecta MySQL
    mys = mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )
    cur = mys.cursor(dictionary=True)

    # conecta Mongo
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DBNAME]

    # lista de tabelas e mapeamento simples
    tables = ["leitores", "livros", "emprestimos"]
    for t in tables:
        cur.execute(f"SELECT * FROM {t}")
        rows = cur.fetchall()
        if rows:
            # transforma chaves para _id quando tiver id_* e remove id duplicados
            docs = []
            for r in rows:
                # tentativa simples de mapear: se existir 'id_' em alguma coluna, use como _id
                if "id_leitor" in r:
                    r["_id"] = r.pop("id_leitor")
                if "id_livro" in r:
                    r["_id"] = r.pop("id_livro")
                if "id_emp" in r:
                    r["_id"] = r.pop("id_emp")
                docs.append(r)
            # remove coleção antiga (opcional)
            if t in db.list_collection_names():
                db[t].drop()
            db[t].insert_many(docs)
            print(f"{len(docs)} registros migrados para {t}")

    cur.close()
    mys.close()

if __name__ == "__main__":
    migrate()
