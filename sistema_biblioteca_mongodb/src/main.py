from src.utils.splash_screen import show_splash
from src.controller.livro_controller import LivroController
from src.controller.leitor_controller import LeitorController
from src.controller.emprestimo_controller import EmprestimoController
from src.reports.relatorios import Relatorios
import sys

GROUP = ["Seu Nome 1", "Seu Nome 2"]  # coloque os nomes do grupo

def menu():
    show_splash(GROUP)
    livro_ctrl = LivroController()
    leitor_ctrl = LeitorController()
    emp_ctrl = EmprestimoController()
    reports = Relatorios()

    while True:
        print("\nMenu Principal")
        print("1 - Relatórios")
        print("2 - Inserir Documentos")
        print("3 - Remover Documentos")
        print("4 - Atualizar Documentos")
        print("5 - Listar (aux)")
        print("6 - Sair")
        opt = input("Selecione: ").strip()
        if opt == "1":
            print("a) Total empréstimos por livro")
            print("b) Itens de empréstimos")
            r = input("Escolha: ")
            if r == "a":
                for rec in reports.total_emprestimos_por_livro():
                    print(f"{rec['_id']} -> {rec['total']}")
            elif r == "b":
                for rec in reports.itens_de_emprestimos():
                    print(rec)
        elif opt == "2":
            print("a) Inserir Livro")
            print("b) Inserir Leitor")
            print("c) Inserir Empréstimo")
            r = input("Escolha: ")
            try:
                if r == "a":
                    _id = int(input("ID Livro: "))
                    titulo = input("Título: ")
                    autor = input("Autor: ")
                    ano = int(input("Ano: "))
                    livro_ctrl.inserir({"_id":_id,"titulo":titulo,"autor":autor,"ano":ano})
                    print("Livro inserido.")
                elif r == "b":
                    _id = int(input("ID Leitor: "))
                    nome = input("Nome: ")
                    email = input("Email: ")
                    telefone = input("Telefone (opcional): ")
                    leitor_ctrl.inserir({"_id":_id,"nome":nome,"email":email,"telefone":telefone})
                    print("Leitor inserido.")
                elif r == "c":
                    _id = int(input("ID Empréstimo: "))
                    id_le = int(input("ID Leitor: "))
                    id_li = int(input("ID Livro: "))
                    data_emp = input("Data empréstimo (YYYY-MM-DD): ")
                    # buscar docs para embed
                    leitor = leitor_ctrl.col.find_one({"_id": id_le}, {"_id":1,"nome":1})
                    livro = livro_ctrl.col.find_one({"_id": id_li}, {"_id":1,"titulo":1})
                    emp_ctrl.inserir({"_id":_id,"leitor":leitor,"livro":livro,"data_emp":data_emp,"data_dev":None})
                    print("Empréstimo inserido.")
            except Exception as e:
                print("Erro:", e)
        elif opt == "3":
            print("a) Remover Livro")
            print("b) Remover Leitor")
            print("c) Remover Empréstimo")
            r = input("Escolha: ")
            try:
                if r == "a":
                    idv = int(input("ID Livro: "))
                    livro_ctrl.remover(idv)
                    print("Remoção concluída.")
                elif r == "b":
                    idv = int(input("ID Leitor: "))
                    leitor_ctrl.remover(idv)
                    print("Remoção concluída.")
                elif r == "c":
                    idv = int(input("ID Empréstimo: "))
                    emp_ctrl.remover(idv)
                    print("Remoção concluída.")
            except Exception as e:
                print("Erro:", e)
        elif opt == "4":
            print("a) Atualizar Livro")
            print("b) Atualizar Leitor")
            print("c) Atualizar Empréstimo")
            r = input("Escolha: ")
            try:
                if r == "a":
                    idv = int(input("ID Livro: "))
                    campo = input("Campo a alterar (titulo/autor/ano): ")
                    novo = input("Novo valor: ")
                    if campo == "ano":
                        novo = int(novo)
                    livro_ctrl.atualizar(idv, {campo: novo})
                    print("Atualizado.")
                elif r == "b":
                    idv = int(input("ID Leitor: "))
                    campo = input("Campo a alterar (nome/email/telefone): ")
                    novo = input("Novo valor: ")
                    leitor_ctrl.atualizar(idv, {campo: novo})
                    print("Atualizado.")
                elif r == "c":
                    idv = int(input("ID Empréstimo: "))
                    campo = input("Campo a alterar (data_dev): ")
                    novo = input("Novo valor (YYYY-MM-DD ou blank): ")
                    if novo.strip() == "":
                        novo = None
                    emp_ctrl.atualizar(idv, {campo: novo})
                    print("Atualizado.")
            except Exception as e:
                print("Erro:", e)
        elif opt == "5":
            print("a) Listar Livros")
            print("b) Listar Leitores")
            print("c) Listar Empréstimos")
            r = input("Escolha: ")
            if r == "a":
                for x in livro_ctrl.listar():
                    print(x)
            elif r == "b":
                for x in leitor_ctrl.listar():
                    print(x)
            elif r == "c":
                for x in emp_ctrl.listar():
                    print(x)
        elif opt == "6":
            print("Saindo...")
            sys.exit(0)
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
