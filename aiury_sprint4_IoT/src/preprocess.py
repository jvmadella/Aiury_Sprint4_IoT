"""
Modulo de pre-processamento de texto
"""

import re
import unicodedata

class TextPreprocessor:

    def __init__(self):
        self.patterns = {
            'urls': re.compile(r'https?://\S+|www\.\S+'),
            'emails': re.compile(r'\S+@\S+'),
            'special_chars': re.compile(r'[^\w\s]'),
            'multiple_spaces': re.compile(r'\s+')
        }

    def remove_accents(self, text):
        if not text:
            return text
        normalized = unicodedata.normalize('NFKD', text)
        return ''.join(c for c in normalized if not unicodedata.combining(c))

    def to_lowercase(self, text):
        return text.lower() if text else text

    def remove_urls_emails(self, text):
        text = self.patterns['urls'].sub(' ', text)
        text = self.patterns['emails'].sub(' ', text)
        return text

    def remove_punctuation(self, text):
        # Preserva apostrofos e hifens dentro de palavras
        text = re.sub(r"(?<!\w)[^\w\s](?!\w)", ' ', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        return text

    def normalize_whitespace(self, text):
        return self.patterns['multiple_spaces'].sub(' ', text).strip()

    def preprocess(self, text):
        if not text or not text.strip():
            return ""
        text = self.to_lowercase(text)
        text = self.remove_accents(text)
        text = self.remove_urls_emails(text)
        text = self.remove_punctuation(text)
        text = self.normalize_whitespace(text)
        return text

preprocessor = TextPreprocessor()
