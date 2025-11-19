from pymongo import MongoClient
from src.utils.config import MONGO_URI, MONGO_DBNAME

def criar_colecoes_e_dados():
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DBNAME]

    # criar coleções se não existirem
    for c in ["livros", "leitores", "emprestimos"]:
        if c not in db.list_collection_names():
            db.create_collection(c)

    # Inserir dados de exemplo (apenas se estiverem vazios)
    if db.livros.count_documents({}) == 0:
        db.livros.insert_many([
            {"_id": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899},
            {"_id": 2, "titulo": "O Senhor dos Anéis", "autor": "J.R.R. Tolkien", "ano": 1954},
            {"_id": 3, "titulo": "Clean Code", "autor": "Robert C. Martin", "ano": 2008}
        ])

    if db.leitores.count_documents({}) == 0:
        db.leitores.insert_many([
            {"_id": 1, "nome": "João Silva", "email": "joao@example.com", "telefone": "1199999-0001"},
            {"_id": 2, "nome": "Maria Souza", "email": "maria@example.com", "telefone": "1199999-0002"}
        ])

    if db.emprestimos.count_documents({}) == 0:
        db.emprestimos.insert_many([
            {"_id": 1, "leitor": {"_id":1, "nome":"João Silva"}, "livro": {"_id":2, "titulo":"O Senhor dos Anéis"}, "data_emp":"2025-10-01", "data_dev": None},
            {"_id": 2, "leitor": {"_id":2, "nome":"Maria Souza"}, "livro": {"_id":1, "titulo":"Dom Casmurro"}, "data_emp":"2025-09-15", "data_dev":"2025-09-30"}
        ])

    print("Coleções criadas e dados de exemplo inseridos.")

if __name__ == "__main__":
    criar_colecoes_e_dados()
