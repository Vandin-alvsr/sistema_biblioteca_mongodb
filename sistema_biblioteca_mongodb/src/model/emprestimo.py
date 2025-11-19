class Emprestimo:
    def __init__(self, id_emp, leitor_doc, livro_doc, data_emp, data_dev=None):
        self.id_emp = id_emp
        self.leitor = leitor_doc    # dicionário/objeto Leitor
        self.livro = livro_doc      # dicionário/objeto Livro
        self.data_emp = data_emp
        self.data_dev = data_dev

    def to_dict(self):
        return {
            "_id": self.id_emp,
            "leitor": self.leitor,
            "livro": self.livro,
            "data_emp": self.data_emp,
            "data_dev": self.data_dev
        }

    def __str__(self):
        return f"{self.id_emp} - {self.livro.get('titulo')} -> {self.leitor.get('nome')} ({self.data_emp})"
