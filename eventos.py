from datetime import datetime
import json
import os

CAMINHO_ARQUIVO = 'dados.json'

def carregar_eventos():
    if os.path.exists(CAMINHO_ARQUIVO) and os.path.getsize(CAMINHO_ARQUIVO):
        with open(CAMINHO_ARQUIVO, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_eventos(eventos):
    with open(CAMINHO_ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(eventos, f, indent=4, ensure_ascii=False)

def cadastrar_evento(eventos):
    nome = input("Nome do evento: ")
    cidade = input("Cidade: ")
    tipo = input("Tipo de evento: ")
    data = input("Data do evento (formato: DD/MM/AAAA): ")
    
    try:
        datetime.strptime(data, "%d/%m/%Y")
    except ValueError:
        print("Data inválida! Utilize o formato dd/mm/aaaa.")
        return
    
    # data = datetime.strptime(dataStr, "%d/%m/%Y")
    try:
        preco = float(input("Preco: "))
    except ValueError:
        print("Preco invalido!")
        return
    
    eventos.append({"nome": nome, "cidade": cidade, "tipo": tipo, "data": data, "preco": preco})
    salvar_eventos(eventos)
    print("Evento cadastrado com sucesso!\n")
    
def listar_eventos(eventos):
    eventos
    if not eventos:
        print("Nenhum evento cadastrado!")
    else:
        eventos_ordenados = sorted(
            eventos,
            key=lambda evento: datetime.strptime(evento["data"], "%d/%m/%Y")
        )
        for evento in eventos_ordenados:
            print(f"""{evento["nome"]} - {evento["cidade"]} - tipo: {evento["tipo"]} - data: {evento["data"]} - R${evento["preco"]:.2f}""")
    
def buscar_por_cidade(eventos):
    cidade = input("Nome da cidade: ")
    encontrados = [evento for evento in eventos if evento["cidade"].lower() == cidade.lower()]
    
    if not encontrados:
        print(f"Nenhum evento encontrado na cidade de {cidade}")
    else:
        for evento in encontrados:
            print(f"""{evento["nome"]} - tipo: {evento["tipo"]} - data:{evento["data"]} R${evento["preco"]:.2f}""")
            
def buscar_por_tipo(eventos):
    tipo = input("Tipo de evento desejado: ")
    encontrados = [evento for evento in eventos if evento["tipo"].lower() == tipo.lower()]
    if not encontrados:
        print(f"Nenhum evento do tipo {tipo} encontrado")
    else:
        for evento in encontrados:
            print(f"""{evento["nome"]} - cidade: {evento["cidade"]} - data:{evento["data"]} R${evento["preco"]:.2f}""")