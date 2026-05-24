"""
Diagnostico para identificar problemas de classificacao
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.classifier import CrisisClassifier

def diagnostico():
    
    classifier = CrisisClassifier()
    
    casos = [
        ("estou muito ansioso", 2),
        ("estou ansioso", 2),
        ("muita ansiedade", 2),
        ("nervoso", 2),
        ("chorando muito", 2),
        ("triste", 1),
        ("sozinho", 1),
        ("quero morrer", 4),
        ("vou me matar", 4),
        ("socorro", 3),
        ("meu marido bateu em mim", 3),
        ("ataque de panico", 3),
    ]
    
    print("\n" + "="*70)
    print("DIAGNOSTICO DO CLASSIFICADOR")
    print("="*70)
    
    for texto, esperado in casos:
        resultado = classifier.classify(texto)
        acertou = resultado['nivel_risco'] == esperado
        
        status = "OK" if acertou else "FALHA"
        
        print(f"\n[{status}] Texto: {texto}")
        print(f"    Esperado: {esperado} | Obtido: {resultado['nivel_risco']}")
        print(f"    Confianca: {resultado['confianca']*100:.1f}%")
        print(f"    Tipo: {resultado['tipo_crise']}")
        
        if not acertou:
            print(f"    >>> Problema: Classificou como nivel {resultado['nivel_risco']}")

if __name__ == "__main__":
    diagnostico()