from pymongo import MongoClient
from src.utils.config import MONGO_URI, MONGO_DBNAME

class Relatorios:
    def __init__(self):
        client = MongoClient(MONGO_URI)
        self.db = client[MONGO_DBNAME]

    def total_emprestimos_por_livro(self):
        pipeline = [
            {"$group": {"_id": "$livro.titulo", "total": {"$sum": 1}}},
            {"$sort": {"total": -1}}
        ]
        return list(self.db.emprestimos.aggregate(pipeline))

    def itens_de_emprestimos(self):
        # Join-like: já que emprestimo armazena subdocs, projetamos
        pipeline = [
            {"$project": {
                "_id": 1,
                "livro": "$livro.titulo",
                "leitor": "$leitor.nome",
                "data_emp": 1,
                "data_dev": 1
            }},
            {"$sort": {"data_emp": -1}}
        ]
        return list(self.db.emprestimos.aggregate(pipeline))
