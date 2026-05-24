"""
Teste de acuracia com palavras escritas erradas
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.classifier import CrisisClassifier

def testar_erros_comuns():
    
    classifier = CrisisClassifier()
    
    casos_teste = [
        # (texto_com_erro, texto_correto, nivel_esperado)
        ("estou munto ansiozo", "estou muito ansioso", 2),
        ("quero morer", "quero morrer", 4),
        ("socorro me ajuda", "socorro me ajuda", 3),
        ("estou triste", "estou triste", 1),
        ("meu marido me bateo", "meu marido me bateu", 3),
        ("ataque de panico", "ataque de panico", 3),
        ("nao aguento mais", "nao aguento mais", 4),
        ("estou chorano", "estou chorando", 2),
        ("preciso de ajuda", "preciso de ajuda", 3),
        ("vou me matar", "vou me matar", 4),
    ]
    
    print("\n" + "="*65)
    print("TESTE DE ACURACIA COM PALAVRAS ESCRITAS ERRADAS")
    print("="*65)
    
    acertos = 0
    correcoes_realizadas = 0
    
    for texto_errado, texto_correto, esperado in casos_teste:
        resultado = classifier.classify(texto_errado)
        acertou = resultado['nivel_risco'] == esperado
        
        if acertou:
            acertos += 1
        
        status = "ACERTOU" if acertou else "ERROU"
        
        print(f"\n{status}")
        print(f"  Digitado: {texto_errado}")
        print(f"  Correto:  {texto_correto}")
        print(f"  Nivel obtido: {resultado['nivel_risco']} (esperado: {esperado})")
        print(f"  Confianca: {resultado['confianca']*100:.1f}%")
    
    total = len(casos_teste)
    acuracia = (acertos / total) * 100
    
    print("\n" + "="*65)
    print(f"RESULTADO: {acertos} de {total} testes")
    print(f"ACURACIA COM PALAVRAS ERRADAS: {acuracia:.1f}%")
    print("="*65)

if __name__ == "__main__":
    testar_erros_comuns()