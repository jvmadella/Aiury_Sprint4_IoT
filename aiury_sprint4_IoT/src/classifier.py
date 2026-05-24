"""
Classificador de Risco para Crise Psicologica - Aiury v2.1
"""

import json
import os
from difflib import get_close_matches
from .preprocess import preprocessor


class CrisisClassifier:

    def __init__(self, model_type='keyword-weighted'):
        self.model_type = model_type
        self.keyword_risk = {}
        self.keyword_types = {}
        self.word_weights = self._init_word_weights()
        self.all_keywords = []
        self._load_rules()
        self._build_keyword_list()

    def _init_word_weights(self):
        return {
            # Nivel 4 - peso maximo
            'suicidio': 1.0, 'morte': 1.0, 'matar': 1.0,
            'machucar': 1.0, 'cortar': 1.0, 'cortando': 1.0,
            'overdose': 1.0, 'remedios': 1.0,
            'vou me matar': 1.0, 'quero morrer': 1.0,
            'acabar com tudo': 1.0, 'nao aguento mais': 1.0,
            'melhor morrer': 1.0, 'enforcar': 1.0, 'pular': 1.0,
            'me machuquei': 1.0, 'nao quero mais viver': 1.0,
            'tomei todos os comprimidos': 1.0,
            # Nivel 3
            'socorro': 0.95, 'violencia': 0.95, 'bater': 0.95,
            'agressao': 0.95, 'agredido': 0.95, 'agredida': 0.95,
            'batendo': 0.95, 'panico': 0.9, 'desesperado': 0.9,
            'desespero': 0.9, 'urgente': 0.9, 'preciso de ajuda': 0.95,
            'medo': 0.8, 'ameaca': 0.9, 'falta de ar': 0.85,
            'coracao acelerado': 0.85, 'nao consigo respirar': 0.9,
            'tremendo muito': 0.85, 'desmaiar': 0.85,
            # Nivel 2
            'ansiedade': 0.75, 'ansioso': 0.75, 'ansiosa': 0.75,
            'nervoso': 0.65, 'nervosa': 0.65,
            'preocupado': 0.65, 'preocupada': 0.65,
            'chorar': 0.65, 'chorando': 0.65, 'angustia': 0.7,
            'insonia': 0.7, 'palpitacao': 0.7, 'tontura': 0.65,
            'deprimido': 0.75, 'deprimida': 0.75,
            'estressado': 0.6, 'estressada': 0.6,
            # Nivel 1
            'triste': 0.45, 'tristeza': 0.45,
            'sozinho': 0.4, 'sozinha': 0.4, 'solidao': 0.4,
            'conversar': 0.35, 'desabafar': 0.35,
            'cansado': 0.35, 'cansada': 0.35,
            'rotina': 0.25, 'trabalho': 0.25,
        }

    def _load_rules(self):
        rules_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            'models', 'regras.json'
        )
        with open(rules_path, 'r', encoding='utf-8') as f:
            rules = json.load(f)

        self.keyword_risk = {int(k): v for k, v in rules['palavras_risco'].items()}
        self.keyword_types = rules['palavras_tipo']

    def _build_keyword_list(self):
        palavras = set()
        for words in self.keyword_risk.values():
            palavras.update(words)
        for words in self.keyword_types.values():
            palavras.update(words)
        palavras.update(self.word_weights.keys())
        self.all_keywords = list(palavras)

    def _correct_word(self, word, cutoff=0.72):
        if word in self.all_keywords:
            return word
        if len(word) < 4:
            return word
        matches = get_close_matches(word, self.all_keywords, n=1, cutoff=cutoff)
        return matches[0] if matches else word

    def _correct_text(self, text):
        words = text.split()
        corrected = []
        for word in words:
            corrected.append(self._correct_word(word) if len(word) > 3 else word)
        return ' '.join(corrected)

    def _calculate_risk_scores(self, text):
        scores = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}

        for level, words in self.keyword_risk.items():
            for word in words:
                if word in text:
                    weight = self.word_weights.get(word, 0.5)
                    scores[level] += weight
                    # Bonus leve por repeticao
                    count = text.count(word)
                    if count > 1:
                        scores[level] += weight * 0.2 * (count - 1)

        # Se nivel 3 supera nivel 1, reduz nivel 1 para evitar empate incorreto
        if scores[3] > 0 and scores[3] >= scores[1]:
            scores[1] *= 0.4

        return scores

    def _identify_crisis_type(self, text):
        type_scores = {}

        for crisis_type, keywords in self.keyword_types.items():
            score = 0
            for keyword in keywords:
                if keyword in text:
                    weight = self.word_weights.get(keyword, 0.5)
                    score += weight
            if score > 0:
                type_scores[crisis_type] = score

        if not type_scores:
            return 'tristeza_profunda'

        # Remove crise_emocional se outro tipo tiver score significativo
        if 'crise_emocional' in type_scores and len(type_scores) > 1:
            others = {k: v for k, v in type_scores.items() if k != 'crise_emocional'}
            if max(others.values()) > 0.3:
                del type_scores['crise_emocional']

        return max(type_scores, key=type_scores.get)

    def _get_risk_label(self, level):
        return {1: 'baixo', 2: 'medio', 3: 'alto', 4: 'critico'}.get(level, 'desconhecido')

    def _generate_suggestion(self, risk_level, crisis_type):
        specific = {
            ('suicidio', 4): "Voce nao esta sozinho. Ligue agora para o CVV: 188 (24h, gratuito). Se estiver em perigo imediato, ligue 192 (SAMU).",
            ('violencia_domestica', 3): "Sua seguranca e prioridade. Ligue 180 (Central de Atendimento a Mulher) ou 190 (Policia).",
            ('violencia_domestica', 4): "Risco iminente. Ligue 190 imediatamente.",
            ('ataque_panico', 3): "Respire devagar: inspire por 4 segundos, segure por 4, expire por 6. Voce vai passar por isso.",
            ('ansiedade', 2): "Tente a tecnica 5-4-3-2-1: veja 5 coisas, toque 4, ouca 3, cheire 2, prove 1. Isso ajuda a ancorar no presente.",
            ('tristeza_profunda', 1): "Compartilhar o que sente ajuda. Converse com alguem de confianca ou ligue 188 (CVV).",
            ('tristeza_profunda', 2): "Voce nao precisa passar por isso sozinho. O CVV oferece apoio emocional 24h pelo 188.",
        }

        key = (crisis_type, risk_level)
        if key in specific:
            return specific[key]

        generic = {
            4: "Ligue 188 (CVV) ou 192 (SAMU). Ajuda disponivel agora.",
            3: "Ligue para o CVV: 188. Eles estao prontos para ajudar.",
            2: "Respire fundo. O CVV oferece apoio emocional 24h pelo 188.",
            1: "O Centro de Valorizacao da Vida oferece apoio 24 horas pelo 188.",
        }
        return generic.get(risk_level, generic[1])

    def classify(self, text):
        if not text or not text.strip():
            return {
                'nivel_risco': 1,
                'nivel_risco_label': 'baixo',
                'tipo_crise': 'nenhum',
                'confianca': 0.5,
                'acionar_emergencia': False,
                'sugestao': 'Por favor, digite uma mensagem para analise.',
                'modelo_usado': self.model_type
            }

        processed = preprocessor.preprocess(text)
        corrected = self._correct_text(processed)

        risk_scores = self._calculate_risk_scores(corrected)
        total_score = sum(risk_scores.values())

        if total_score == 0:
            return {
                'nivel_risco': 1,
                'nivel_risco_label': 'baixo',
                'tipo_crise': 'tristeza_profunda',
                'confianca': 0.6,
                'acionar_emergencia': False,
                'sugestao': self._generate_suggestion(1, 'tristeza_profunda'),
                'modelo_usado': self.model_type
            }

        risk_level = max(risk_scores, key=risk_scores.get)

        # Confianca real baseada na proporcao do score vencedor
        raw_conf = risk_scores[risk_level] / total_score
        confidence = round(min(0.97, raw_conf), 3)

        crisis_type = self._identify_crisis_type(corrected)
        suggestion = self._generate_suggestion(risk_level, crisis_type)

        return {
            'nivel_risco': risk_level,
            'nivel_risco_label': self._get_risk_label(risk_level),
            'tipo_crise': crisis_type,
            'confianca': confidence,
            'acionar_emergencia': risk_level >= 4,
            'sugestao': suggestion,
            'modelo_usado': self.model_type
        }


classifier = CrisisClassifier()
