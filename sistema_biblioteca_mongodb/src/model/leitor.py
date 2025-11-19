class Leitor:
    def __init__(self, id_leitor, nome, cpf, email, telefone=None):
        self.id_leitor = id_leitor
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone

    def to_dict(self):
        return {
            "_id": self.id_leitor,
            "nome": self.nome,
            "cpf": self.cpf,
            "email": self.email,
            "telefone": self.telefone
        }
    

    def __str__(self):
        return f"{self.id_leitor} - {self.nome} ({self.email})"
