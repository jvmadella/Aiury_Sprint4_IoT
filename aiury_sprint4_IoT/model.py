"""
Script de geracao/atualizacao do arquivo de regras do modelo Aiury.
Execute este script sempre que quiser adicionar ou editar palavras-chave.
"""

import os
import json

os.makedirs('models', exist_ok=True)

palavras_risco = {
    "4": [
        "machucar", "machucando", "cortar", "cortando",
        "matar", "morte", "morrer", "suicidio",
        "acabar com tudo", "vou me matar", "quero morrer",
        "nao aguento mais", "melhor morrer", "sem saida",
        "remedios", "overdose", "pular", "enforcar",
        "nao quero mais viver", "vou acabar com minha vida",
        "me machuquei", "tomei todos os comprimidos"
    ],
    "3": [
        "panico", "ataque de panico", "desesperado", "desespero",
        "socorro", "urgente", "preciso de ajuda", "medo",
        "violencia", "bater", "agressao", "ameaca",
        "gritando", "sangue", "fuga", "escapar",
        "agredido", "agredida", "batendo", "ele me bate",
        "ela me bate", "estou sendo agredido", "estou sendo agredida",
        "coracao acelerado", "falta de ar", "nao consigo respirar",
        "tremendo muito", "desmaiar"
    ],
    "2": [
        "ansiedade", "ansioso", "ansiosa", "nervoso", "nervosa",
        "preocupado", "preocupada", "inseguro", "insegura",
        "chorar", "chorando", "angustia",
        "sem sono", "insonia", "palpitacao", "tontura",
        "estressado", "estressada", "deprimido", "deprimida",
        "sem energia", "sem motivacao", "vazio", "vazia"
    ],
    "1": [
        "triste", "tristeza", "sozinho", "sozinha", "solidao",
        "conversar", "desabafar", "cansado", "cansada",
        "rotina", "trabalho", "escola", "faculdade",
        "chateado", "chateada", "mal humor", "dia ruim"
    ]
}

palavras_tipo = {
    "suicidio": [
        "machucar", "cortar", "matar", "morte", "suicidio",
        "acabar com tudo", "vou me matar", "quero morrer",
        "nao aguento mais", "remedios", "overdose", "enforcar",
        "pular", "me machuquei", "nao quero mais viver"
    ],
    "violencia_domestica": [
        "violencia", "bater", "agressao", "ameaca",
        "marido", "esposa", "companheiro", "namorado", "namorada",
        "socorro", "gritando", "sangue", "agredido", "agredida",
        "batendo", "ele me bate", "ela me bate",
        "estou sendo agredido", "estou sendo agredida"
    ],
    "ataque_panico": [
        "panico", "ataque de panico", "desesperado", "falta de ar",
        "palpitacao", "tontura", "medo extremo", "coracao acelerado",
        "nao consigo respirar", "tremendo muito", "desmaiar"
    ],
    "ansiedade": [
        "ansiedade", "ansioso", "ansiosa", "nervoso", "nervosa",
        "preocupado", "preocupada", "inquieto", "angustia",
        "insonia", "sem sono", "estressado", "estressada"
    ],
    "tristeza_profunda": [
        "tristeza", "deprimido", "deprimida", "chorar", "desanimado",
        "sem vontade", "vazio", "vazia", "sem energia", "sem motivacao"
    ],
    "crise_emocional": [
        "desespero", "confuso", "perdido", "chorando muito",
        "nao sei o que fazer"
    ]
}

regras = {
    "palavras_risco": palavras_risco,
    "palavras_tipo": palavras_tipo
}

with open('models/regras.json', 'w', encoding='utf-8') as f:
    json.dump(regras, f, ensure_ascii=False, indent=2)

print("Modelo atualizado com sucesso em models/regras.json")
