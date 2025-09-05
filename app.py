import sys
from pprint import pprint
from utils import parse_json_input, JSONInputError
from db import create_one, read_many, update_many, delete_many

MENU = """
============================
 CRUD MongoDB com PyMongo
============================
[1] Criar (Create)
[2] Ler (Read)
[3] Atualizar (Update)
[4] Deletar (Delete)
[0] Sair
"""

def prompt_json(msg: str):
    print(msg)
    raw = input("> ").strip()
    try:
        return parse_json_input(raw)
    except JSONInputError as e:
        print(f"Erro: {e}")
        return None

def action_create():
    doc = prompt_json("Informe o documento JSON. Ex: {\"nome\": \"Ana\", \"idade\": 25}")
    if doc is None: 
        return
    _id = create_one(doc)
    print(f"✅ Documento inserido com _id = {_id}")

def action_read():
    filt = prompt_json("Informe o filtro JSON. Ex: {} ou {\"idade\": {\"$gte\": 18}}")
    if filt is None: 
        return
    docs = read_many(filt)
    if not docs:
        print("Nenhum documento encontrado.")
    else:
        for d in docs:
            pprint(d, sort_dicts=False)

def action_update():
    filt = prompt_json("Informe o filtro. Ex: {\"nome\": \"Ana\"}")
    if filt is None: 
        return
    update = prompt_json("Informe os dados para atualizar. Ex: {\"idade\": 26}")
    if update is None: 
        return
    count = update_many(filt, update)
    print(f"✅ {count} documento(s) atualizado(s).")

def action_delete():
    filt = prompt_json("Informe o filtro. Ex: {\"nome\": \"Ana\"}")
    if filt is None: 
        return
    count = delete_many(filt)
    print(f"🗑️  {count} documento(s) deletado(s).")

def main():
    while True:
        print(MENU)
        opt = input("Escolha uma opção: ").strip()
        if opt == "1":
            action_create()
        elif opt == "2":
            action_read()
        elif opt == "3":
            action_update()
        elif opt == "4":
            action_delete()
        elif opt == "0":
            print("Até mais!")
            sys.exit(0)
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
