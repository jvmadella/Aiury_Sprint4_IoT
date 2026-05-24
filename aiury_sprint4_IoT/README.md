# 🌿 Aiury — Classificador de Risco em Crise Psicológica

[![Python](https://img.shields.io/badge/python-3.10+-green.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-2.3.3-red.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

API REST + Interface Web para classificação automática de mensagens de pessoas em situação de crise psicológica ou social. Identifica o **nível de risco** e o **tipo de crise**, sugerindo acolhimento adequado.

---

## 🚀 Como rodar (sem Docker)

### Pré-requisitos
- Python 3.10 ou superior
- pip

### Passo a passo

```bash
# 1. Entre na pasta do projeto
cd aiury_sprint4

# 2. (Opcional, recomendado) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Inicie a API
python app.py
```

Acesse no navegador: **http://localhost:5000**

---

## 🐳 Como rodar com Docker

```bash
# Build da imagem
docker build -t aiury .

# Rodar o container
docker run -p 5000:5000 aiury
```

Acesse: **http://localhost:5000**

---

## 🔗 Endpoints da API

| Método | Endpoint            | Descrição                        |
|--------|---------------------|----------------------------------|
| GET    | `/`                 | Interface web de demonstração    |
| POST   | `/api/classificar`  | Classifica uma mensagem (JSON)   |
| GET    | `/api/classificar`  | Classifica via query string      |
| GET    | `/api/health`       | Status da API                    |
| GET    | `/api/logs`         | Últimas classificações           |
| GET    | `/api/info`         | Informações do modelo            |

### Exemplo de requisição (POST)

```bash
curl -X POST http://localhost:5000/api/classificar \
  -H "Content-Type: application/json" \
  -d '{"texto": "estou muito ansioso e nao consigo dormir"}'
```

### Exemplo de resposta

```json
{
  "nivel_risco": 2,
  "nivel_risco_label": "medio",
  "tipo_crise": "ansiedade",
  "confianca": 0.87,
  "acionar_emergencia": false,
  "sugestao": "Tente a tecnica 5-4-3-2-1...",
  "modelo_usado": "keyword-weighted",
  "timestamp": "2026-05-24T15:30:00"
}
```

### Exemplo via GET (para testes rápidos no navegador)

```
http://localhost:5000/api/classificar?texto=estou ansioso
```

---

## 📊 Níveis de Risco

| Nível | Label    | Exemplos de gatilho                            | Ação sugerida              |
|-------|----------|------------------------------------------------|----------------------------|
| 4     | Crítico  | "vou me matar", "overdose", "quero morrer"     | CVV 188 / SAMU 192         |
| 3     | Alto     | "socorro", "meu marido me bateu", "pânico"     | CVV 188 / PM 190 / 180     |
| 2     | Médio    | "ansiedade", "chorando", "deprimido"           | Técnicas de respiração     |
| 1     | Baixo    | "triste", "cansado", "queria conversar"        | Conteúdo preventivo        |

---

## 🧪 Executar testes

```bash
# Avaliação completa com dataset de referência
python scripts/avaliar_modelo.py

# Testes unitários com tipo de crise
python tests/test_classifier.py

# Teste com palavras escritas erradas
python tests/test_erros.py

# Diagnóstico rápido
python tests/diagnostico.py
```

---

## 🗂 Estrutura do projeto

```
aiury_sprint4/
├── app.py                  # Servidor Flask + interface web
├── model.py                # Gera/atualiza o dicionário de regras
├── requirements.txt
├── Dockerfile
├── models/
│   └── regras.json         # Base de palavras-chave por nível e tipo
├── src/
│   ├── classifier.py       # Motor de classificação com pesos
│   └── preprocess.py       # Normalização de texto (acento, caixa, etc)
├── scripts/
│   └── avaliar_modelo.py   # Script de avaliação com métricas
├── tests/
│   ├── test_classifier.py  # Testes de nível + tipo de crise
│   ├── test_erros.py       # Testes com erros ortográficos
│   └── diagnostico.py      # Diagnóstico rápido
└── docs/
    └── evidencias.txt      # Gerado automaticamente pelos scripts de teste
```

---

## 👥 Integrantes

- João Victor Madella — RM 561007
- Nathália Mantovani de Falco — RM 99904
- Renato de Angelo — RM 560585
