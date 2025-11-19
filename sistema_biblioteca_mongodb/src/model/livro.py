class Livro:
    def __init__(self, id_livro, titulo, autor, ano):
        self.id_livro = id_livro
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

    def to_dict(self):
        return {
            "_id": self.id_livro,
            "titulo": self.titulo,
            "autor": self.autor,
            "ano": self.ano
        }

    def __str__(self):
        return f"{self.id_livro} - {self.titulo} ({self.autor}, {self.ano})"
