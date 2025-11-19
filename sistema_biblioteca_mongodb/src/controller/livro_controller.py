from pymongo import MongoClient
from src.utils.config import MONGO_URI, MONGO_DBNAME

class LivroController:
    def __init__(self):
        client = MongoClient(MONGO_URI)
        self.db = client[MONGO_DBNAME]
        self.col = self.db.livros

    def inserir(self, livro_dict):
        # verifica existência por _id
        if self.col.count_documents({"_id": livro_dict["_id"]}) > 0:
            raise ValueError("Livro com esse id já existe.")
        self.col.insert_one(livro_dict)
        return True

    def atualizar(self, id_livro, updates):
        res = self.col.update_one({"_id": id_livro}, {"$set": updates})
        return res.modified_count

    def remover(self, id_livro):
        # verificação se há empréstimos com esse livro
        emprestimos = self.db.emprestimos.count_documents({"livro._id": id_livro})
        if emprestimos > 0:
            raise ValueError("Livro possui empréstimos, não pode ser removido.")
        res = self.col.delete_one({"_id": id_livro})
        return res.deleted_count

    def listar(self, filtro=None):
        filtro = filtro or {}
        return list(self.col.find(filtro, {"_id":1, "titulo":1, "autor":1, "ano":1}))
