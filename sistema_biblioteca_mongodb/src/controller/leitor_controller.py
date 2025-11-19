from pymongo import MongoClient
from src.utils.config import MONGO_URI, MONGO_DBNAME

class LeitorController:
    def __init__(self):
        client = MongoClient(MONGO_URI)
        self.db = client[MONGO_DBNAME]
        self.col = self.db.leitores

    def inserir(self, leitor_dict):
        if self.col.count_documents({"_id": leitor_dict["_id"]}) > 0:
            raise ValueError("Leitor com esse id já existe.")
        self.col.insert_one(leitor_dict)
        return True

    def atualizar(self, id_leitor, updates):
        res = self.col.update_one({"_id": id_leitor}, {"$set": updates})
        return res.modified_count

    def remover(self, id_leitor):
        # verificação se há empréstimos com esse leitor
        emprestimos = self.db.emprestimos.count_documents({"leitor._id": id_leitor})
        if emprestimos > 0:
            raise ValueError("Leitor possui empréstimos, não pode ser removido.")
        res = self.col.delete_one({"_id": id_leitor})
        return res.deleted_count

    def listar(self, filtro=None):
        filtro = filtro or {}
        return list(self.col.find(filtro, {"_id":1, "nome":1, "email":1}))
