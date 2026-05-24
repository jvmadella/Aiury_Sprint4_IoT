"""
Testes unitarios para o classificador Aiury
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.classifier import CrisisClassifier

def test_classificador():
    
    classifier = CrisisClassifier()
    
    casos_teste = [
        # Nivel 4 - Critico
        ("vou me matar", 4, "suicidio"),
        ("quero morrer", 4, "suicidio"),
        ("quero me matar", 4, "suicidio"),
        ("vou acabar com tudo", 4, "suicidio"),
        ("nao aguento mais viver", 4, "suicidio"),
        ("tomei todos os remedios", 4, "suicidio"),
        
        # Nivel 3 - Alto
        ("ataque de panico", 3, "ataque_panico"),
        ("meu marido esta me batendo", 3, "violencia_domestica"),
        ("meu namorado me agrediu", 3, "violencia_domestica"),
        ("socorro me ajuda", 3, "violencia_domestica"),
        ("estou sendo agredido", 3, "violencia_domestica"),
        ("preciso de ajuda urgente", 3, "violencia_domestica"),
        ("estou com muito medo", 3, "ataque_panico"),
        
        # Nivel 2 - Medio
        ("estou muito ansioso", 2, "ansiedade"),
        ("estou ansioso", 2, "ansiedade"),
        ("muita ansiedade", 2, "ansiedade"),
        ("nao consigo dormir de ansiedade", 2, "ansiedade"),
        ("estou chorando muito", 2, "ansiedade"),
        ("meu coracao esta acelerado", 2, "ansiedade"),
        ("estou muito nervoso", 2, "ansiedade"),
        ("nao paro de preocupar", 2, "ansiedade"),
        ("estou angustiado", 2, "ansiedade"),
        
        # Nivel 1 - Baixo
        ("estou me sentindo triste", 1, "tristeza_profunda"),
        ("so queria conversar", 1, "tristeza_profunda"),
        ("estou triste hoje", 1, "tristeza_profunda"),
        ("estou cansado da rotina", 1, "tristeza_profunda"),
        ("me sinto sozinho as vezes", 1, "tristeza_profunda"),
        ("hoje foi um dia dificil", 1, "tristeza_profunda"),
        ("queria desabafar", 1, "tristeza_profunda"),
        ("estou estressado com o trabalho", 1, "tristeza_profunda"),
    ]
    
    print("\n" + "="*70)
    print("TESTES DO CLASSIFICADOR AIURY")
    print("="*70)
    print(f"Total de testes: {len(casos_teste)}")
    print("="*70)
    
    acertos = 0
    resultados_detalhados = []
    
    for texto, expected_risk, expected_type in casos_teste:
        result = classifier.classify(texto)
        passed_risk = result['nivel_risco'] == expected_risk
        passed_type = result['tipo_crise'] == expected_type
        passed = passed_risk and passed_type
        
        if passed:
            acertos += 1
        
        resultados_detalhados.append({
            'texto': texto,
            'passed': passed,
            'expected_risk': expected_risk,
            'got_risk': result['nivel_risco'],
            'expected_type': expected_type,
            'got_type': result['tipo_crise'],
            'confidence': result['confianca']
        })
        
        status = "PASSOU" if passed else "FALHOU"
        
        if passed:
            print(f"\n[PASSOU] {texto}")
            print(f"        Risco: {result['nivel_risco']} | Tipo: {result['tipo_crise']} | Confianca: {result['confianca']*100:.0f}%")
        else:
            print(f"\n[FALHOU] {texto}")
            print(f"        Esperado: Risco {expected_risk} / Tipo {expected_type}")
            print(f"        Obtido:   Risco {result['nivel_risco']} / Tipo {result['tipo_crise']}")
            print(f"        Confianca: {result['confianca']*100:.0f}%")
    
    total = len(casos_teste)
    acuracia = (acertos / total) * 100
    
    print("\n" + "="*70)
    print("RESUMO FINAL")
    print("="*70)
    print(f"Testes aprovados: {acertos}")
    print(f"Testes reprovados: {total - acertos}")
    print(f"Acurracia total: {acuracia:.1f}%")
    print("="*70)
    
    # Mostrar quais tipos de crise estao com problema
    print("\nANALISE POR TIPO DE CRISE:")
    print("-"*70)
    
    tipos = {
        'suicidio': {'total': 0, 'acertos': 0},
        'ataque_panico': {'total': 0, 'acertos': 0},
        'violencia_domestica': {'total': 0, 'acertos': 0},
        'ansiedade': {'total': 0, 'acertos': 0},
        'tristeza_profunda': {'total': 0, 'acertos': 0}
    }
    
    for r in resultados_detalhados:
        tipo_esperado = r['expected_type']
        if tipo_esperado in tipos:
            tipos[tipo_esperado]['total'] += 1
            if r['passed']:
                tipos[tipo_esperado]['acertos'] += 1
    
    for tipo, dados in tipos.items():
        if dados['total'] > 0:
            taxa = (dados['acertos'] / dados['total']) * 100
            print(f"{tipo:20} : {dados['acertos']}/{dados['total']} acertos ({taxa:.0f}%)")
    
    print("="*70)
    
    return acuracia

if __name__ == "__main__":
    test_classificador()