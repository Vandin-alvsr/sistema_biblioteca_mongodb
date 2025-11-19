# Sistema Biblioteca - MongoDB (C3)

Projeto para a disciplina Banco de Dados (Trabalho C3) — conversão do projeto de biblioteca (C2) para MongoDB.

## Requisitos
- Python 3.8+
- MongoDB rodando localmente (padrão `mongodb://localhost:27017`)
- pip packages: veja `requirements.txt`

## Instalação (Linux)
```bash
git clone <seu-repo>
cd sistema_biblioteca_mongodb
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Execução
1. Configure `src/utils/config.py` (URI MongoDB e, se usar migração, credenciais MySQL).
2. Criar coleções e inserir dados exemplo:
```bash
python3 src/create_collections_and_data.py
```
3. (Opcional) Migrar do MySQL (se você quiser migrar dados do projeto C2):
```bash
python3 src/migrate_mysql_to_mongo.py
```
4. Rodar a aplicação (console):
```bash
python3 src/main.py
```

## Entregáveis
- Script criação coleções: `src/create_collections_and_data.py`
- Código fonte: `src/`
- Diagrama relacional: `diagrams/esquema_relacional.puml`
- Vídeo demonstrativo (gravar localmente)
- README (este arquivo)

## Observações
- IDs primários são mantidos via campo `_id` (usamos inteiros para facilitar comparações com o projeto relacional).
- Ao remover documento, controladores checam referências em coleções filhas.
