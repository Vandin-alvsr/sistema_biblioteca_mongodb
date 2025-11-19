from src.utils.config import MONGO_URI, MONGO_DBNAME
from pymongo import MongoClient

def show_splash(group_members):
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DBNAME]
    counts = {
        "livros": db.livros.count_documents({}),
        "leitores": db.leitores.count_documents({}),
        "emprestimos": db.emprestimos.count_documents({})
    }

    print("="*50)
    print("SISTEMA BIBLIOTECA - MONGO DB")
    print("Disciplina: Banco de Dados - Professor: Howard Roatti")
    print("Grupo:", ", ".join(group_members))
    print("-"*50)
    print(f"Livros: {counts['livros']}  |  Leitores: {counts['leitores']}  |  Empréstimos: {counts['emprestimos']}")
    print("="*50)
