from pymongo import MongoClient
from src.utils.config import MONGO_URI, MONGO_DBNAME
from datetime import datetime

class EmprestimoController:
    def __init__(self):
        client = MongoClient(MONGO_URI)
        self.db = client[MONGO_DBNAME]
        self.col = self.db.emprestimos

    def inserir(self, emprestimo_dict):
        # valida se leitor e livro existem
        if self.db.leitores.count_documents({"_id": emprestimo_dict["leitor"]["_id"]}) == 0:
            raise ValueError("Leitor não existe.")
        if self.db.livros.count_documents({"_id": emprestimo_dict["livro"]["_id"]}) == 0:
            raise ValueError("Livro não existe.")
        if self.col.count_documents({"_id": emprestimo_dict["_id"]}) > 0:
            raise ValueError("Empréstimo com esse id já existe.")
        self.col.insert_one(emprestimo_dict)
        return True

    def atualizar(self, id_emp, updates):
        res = self.col.update_one({"_id": id_emp}, {"$set": updates})
        return res.modified_count

    def remover(self, id_emp):
        res = self.col.delete_one({"_id": id_emp})
        return res.deleted_count

    def listar(self, filtro=None):
        filtro = filtro or {}
        return list(self.col.find(filtro))
