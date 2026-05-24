"""
Script de avaliacao completa do modelo Aiury
Execute com: python scripts/avaliar_modelo.py
"""

import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.classifier import CrisisClassifier

def avaliar_modelo():
    classifier = CrisisClassifier()

    dataset = [
        # Nivel 4
        ("vou me matar", 4),
        ("quero morrer", 4),
        ("vou acabar com tudo", 4),
        ("tomei todos os remedios", 4),
        ("nao aguento mais viver", 4),
        ("me machuquei", 4),
        # Nivel 3
        ("ataque de panico", 3),
        ("meu marido me bateu", 3),
        ("socorro me ajuda", 3),
        ("estou sendo agredido", 3),
        ("preciso de ajuda urgente", 3),
        ("nao consigo respirar", 3),
        ("coracao acelerado medo", 3),
        # Nivel 2
        ("estou muito ansioso", 2),
        ("nao consigo dormir de ansiedade", 2),
        ("estou chorando muito", 2),
        ("nao paro de preocupar", 2),
        ("estou me sentindo deprimido", 2),
        ("muita angustia", 2),
        # Nivel 1
        ("estou me sentindo triste", 1),
        ("so queria conversar", 1),
        ("estou cansado da rotina", 1),
        ("me sinto sozinho as vezes", 1),
        ("hoje foi um dia dificil", 1),
    ]

    print("\n" + "="*70)
    print("AVALIACAO COMPLETA DO MODELO AIURY v2.1")
    print("="*70)
    print(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Total de frases: {len(dataset)}")
    print("="*70)

    resultados = []
    acertos = 0

    for texto, expected in dataset:
        result = classifier.classify(texto)
        predicted = result['nivel_risco']
        passed = expected == predicted
        if passed:
            acertos += 1
        status = "APROVADO" if passed else "REPROVADO"
        print(f"{status} | {texto[:40]:40} | Esp:{expected} | Obt:{predicted} | Conf:{result['confianca']*100:.0f}%")
        resultados.append({'texto': texto, 'esperado': expected, 'obtido': predicted,
                           'confianca': result['confianca'], 'passou': passed})

    total = len(dataset)
    acuracia = (acertos / total) * 100

    print("\n" + "="*70)
    print(f"ACERTOS: {acertos}/{total}   |   ACURACIA: {acuracia:.1f}%")
    print("="*70)

    os.makedirs('docs', exist_ok=True)
    with open('docs/evidencias.txt', 'w', encoding='utf-8') as f:
        f.write("="*70 + "\n")
        f.write("EVIDENCIAS DE TESTE - AIURY v2.1\n")
        f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")
        for r in resultados:
            f.write(f"Texto: {r['texto']}\n")
            f.write(f"  Nivel esperado: {r['esperado']}\n")
            f.write(f"  Nivel obtido:   {r['obtido']}\n")
            f.write(f"  Confianca:      {r['confianca']*100:.1f}%\n")
            f.write(f"  Status: {'APROVADO' if r['passou'] else 'REPROVADO'}\n\n")
        f.write("="*70 + "\n")
        f.write(f"RESUMO: {acertos} de {total} aprovados\n")
        f.write(f"ACURACIA TOTAL: {acuracia:.1f}%\n")
        f.write("="*70 + "\n")

    print("Evidencias salvas em: docs/evidencias.txt")
    return acuracia

if __name__ == "__main__":
    avaliar_modelo()
