"""
Aiury API - Servico de Classificacao de Risco em Crise Psicologica
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from src.classifier import classifier
import logging
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

test_logs = []

HTML_PAGE = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aiury - Sistema de Acolhimento Inteligente</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.4);
            max-width: 680px;
            width: 100%;
            overflow: hidden;
        }

        .header {
            background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
            padding: 30px 40px;
            text-align: center;
            color: white;
        }

        .header h1 { font-size: 32px; font-weight: 700; letter-spacing: 2px; }
        .header p { font-size: 14px; opacity: 0.9; margin-top: 6px; }

        .body { padding: 35px 40px; }

        .disclaimer {
            background: #f0f9ff;
            border-left: 4px solid #3498db;
            padding: 12px 16px;
            border-radius: 6px;
            font-size: 13px;
            color: #555;
            margin-bottom: 25px;
            line-height: 1.5;
        }

        textarea {
            width: 100%;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 12px;
            font-size: 15px;
            font-family: inherit;
            resize: vertical;
            min-height: 110px;
            transition: border-color 0.3s;
            color: #333;
        }

        textarea:focus { outline: none; border-color: #2ecc71; }

        .btn-send {
            background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
            color: white;
            border: none;
            padding: 14px 28px;
            font-size: 16px;
            border-radius: 12px;
            cursor: pointer;
            width: 100%;
            margin-top: 15px;
            font-weight: 600;
            transition: opacity 0.2s, transform 0.1s;
        }

        .btn-send:hover { opacity: 0.92; transform: translateY(-1px); }
        .btn-send:active { transform: translateY(0); }

        .shortcut { text-align: right; font-size: 11px; color: #aaa; margin-top: 6px; }

        .resultado { margin-top: 25px; border-radius: 14px; display: none; overflow: hidden; }

        .risk-header { padding: 16px 20px; font-weight: 700; font-size: 16px; color: white; }
        .risk-body { padding: 18px 20px; }

        .risk-4 .risk-header { background: #c0392b; }
        .risk-4 .risk-body { background: #fdf0ef; border: 2px solid #c0392b; border-top: none; border-radius: 0 0 12px 12px; }

        .risk-3 .risk-header { background: #d35400; }
        .risk-3 .risk-body { background: #fef5ec; border: 2px solid #d35400; border-top: none; border-radius: 0 0 12px 12px; }

        .risk-2 .risk-header { background: #2980b9; }
        .risk-2 .risk-body { background: #eaf4fb; border: 2px solid #2980b9; border-top: none; border-radius: 0 0 12px 12px; }

        .risk-1 .risk-header { background: #27ae60; }
        .risk-1 .risk-body { background: #eafaf1; border: 2px solid #27ae60; border-top: none; border-radius: 0 0 12px 12px; }

        .user-msg { font-style: italic; color: #666; font-size: 13px; margin-bottom: 14px; background: rgba(0,0,0,0.04); padding: 8px 12px; border-radius: 8px; }
        .info-row { font-size: 14px; margin-bottom: 8px; }
        .info-label { font-weight: 600; color: #333; }
        .suggestion { margin-top: 14px; padding: 12px 15px; background: rgba(0,0,0,0.04); border-radius: 10px; font-size: 14px; line-height: 1.6; }
        .confidence { font-size: 12px; color: #888; margin-top: 10px; }

        .emergency {
            background: #c0392b;
            color: white;
            padding: 13px 16px;
            border-radius: 10px;
            text-align: center;
            margin-top: 14px;
            font-weight: 700;
            font-size: 14px;
            animation: pulse 1.5s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.85; }
        }

        .loading { text-align: center; margin-top: 20px; display: none; }
        .spinner {
            border: 3px solid #eee;
            border-top: 3px solid #2ecc71;
            border-radius: 50%;
            width: 38px; height: 38px;
            animation: spin 0.7s linear infinite;
            margin: 0 auto;
        }
        @keyframes spin { to { transform: rotate(360deg); } }

        .footer {
            text-align: center;
            padding: 18px 40px;
            background: #f8f8f8;
            border-top: 1px solid #eee;
            color: #888;
            font-size: 12px;
            line-height: 1.8;
        }

        .footer strong { color: #555; }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>🌿 AIURY</h1>
        <p>Sistema de Acolhimento Inteligente em Crise Psicológica</p>
    </div>
    <div class="body">
        <div class="disclaimer">
            💙 <strong>Espaço seguro e anônimo.</strong> Nenhuma mensagem é armazenada.
            Em emergências, ligue <strong>188</strong> (CVV) ou <strong>192</strong> (SAMU).
        </div>

        <textarea id="message" placeholder="Descreva como você está se sentindo agora..."></textarea>
        <button class="btn-send" onclick="classify()">Analisar mensagem</button>
        <div class="shortcut">Ctrl + Enter para enviar</div>

        <div class="loading" id="loading">
            <div class="spinner"></div>
            <p style="margin-top:10px;color:#888;font-size:13px;">Processando...</p>
        </div>

        <div id="result" class="resultado"></div>
    </div>
    <div class="footer">
        <strong>Centro de Valorização da Vida</strong> — Telefone: 188 (24h, gratuito)<br>
        SAMU: 192 &nbsp;|&nbsp; Polícia: 190 &nbsp;|&nbsp; Central da Mulher: 180
    </div>
</div>

<script>
    async function classify() {
        const message = document.getElementById('message').value;
        if (!message.trim()) { alert('Por favor, digite uma mensagem.'); return; }

        document.getElementById('loading').style.display = 'block';
        document.getElementById('result').style.display = 'none';

        try {
            const res = await fetch('/api/classificar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ texto: message })
            });
            const data = await res.json();
            displayResult(data, message);
        } catch (e) {
            document.getElementById('result').innerHTML = '<p style="color:#c0392b;padding:15px;">Erro ao processar. Tente novamente.</p>';
            document.getElementById('result').style.display = 'block';
        } finally {
            document.getElementById('loading').style.display = 'none';
        }
    }

    function displayResult(data, message) {
        const riskConfig = {
            4: { cls: 'risk-4', title: '🚨 NÍVEL CRÍTICO — Procure ajuda imediatamente' },
            3: { cls: 'risk-3', title: '🔴 NÍVEL ALTO — Apoio urgente necessário' },
            2: { cls: 'risk-2', title: '🟡 NÍVEL MÉDIO — Acompanhamento indicado' },
            1: { cls: 'risk-1', title: '🟢 NÍVEL BAIXO — Acolhimento preventivo' }
        };

        const cfg = riskConfig[data.nivel_risco] || riskConfig[1];
        const tipo = data.tipo_crise.replace(/_/g, ' ');
        const tipoLabel = tipo.charAt(0).toUpperCase() + tipo.slice(1);
        const confPct = Math.round(data.confianca * 100);

        let emergency = data.acionar_emergencia
            ? `<div class="emergency">⚠️ ATENÇÃO: Se você está em risco imediato, ligue 192 (SAMU) ou 188 (CVV)</div>`
            : '';

        document.getElementById('result').innerHTML = `
            <div class="${cfg.cls}">
                <div class="risk-header">${cfg.title}</div>
                <div class="risk-body">
                    <div class="user-msg">"${message.substring(0, 120)}${message.length > 120 ? '…' : ''}"</div>
                    <div class="info-row"><span class="info-label">Tipo de crise identificado:</span> ${tipoLabel}</div>
                    <div class="suggestion">💬 <strong>Sugestão de acolhimento:</strong><br>${data.sugestao}</div>
                    <div class="confidence">Confiança da análise: ${confPct}% &nbsp;|&nbsp; Modelo: ${data.modelo_usado}</div>
                    ${emergency}
                </div>
            </div>`;

        document.getElementById('result').style.display = 'block';
    }

    document.getElementById('message').addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') classify();
    });
</script>
</body>
</html>
'''


@app.route('/')
def home():
    return render_template_string(HTML_PAGE)


@app.route('/api/classificar', methods=['POST', 'GET'])
def api_classificar():
    try:
        if request.method == 'POST':
            data = request.get_json()
            texto = data.get('texto') or data.get('mensagem') if data else None
        else:
            texto = request.args.get('texto') or request.args.get('mensagem')

        if not texto:
            return jsonify({'erro': "Campo 'texto' e obrigatorio"}), 400

        resultado = classifier.classify(texto)
        resultado['timestamp'] = datetime.now().isoformat()

        test_logs.append({
            'timestamp': resultado['timestamp'],
            'texto_preview': texto[:80],
            'nivel_risco': resultado['nivel_risco'],
            'tipo_crise': resultado['tipo_crise'],
            'confianca': resultado['confianca']
        })
        if len(test_logs) > 200:
            test_logs.pop(0)

        logger.info(f"[CLASSIFICACAO] nivel={resultado['nivel_risco']} tipo={resultado['tipo_crise']} texto='{texto[:50]}'")

        return jsonify(resultado)

    except Exception as e:
        logger.error(f"Erro na classificacao: {str(e)}")
        return jsonify({'erro': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'online', 'timestamp': datetime.now().isoformat(), 'versao': '2.1.0'})


@app.route('/api/logs', methods=['GET'])
def logs():
    limit = request.args.get('limit', 20, type=int)
    return jsonify({'total': len(test_logs), 'logs': test_logs[-limit:]})


@app.route('/api/info', methods=['GET'])
def info():
    return jsonify({
        'nome': 'Aiury - Classificador de Crise Psicologica',
        'versao': '2.1.0',
        'modelo': classifier.model_type,
        'niveis_risco': {
            '1': 'Baixo', '2': 'Medio', '3': 'Alto', '4': 'Critico'
        },
        'tipos_crise': list(classifier.keyword_types.keys()),
        'endpoints': [
            'GET  /',
            'POST /api/classificar  { "texto": "..." }',
            'GET  /api/classificar?texto=...',
            'GET  /api/health',
            'GET  /api/logs?limit=20',
            'GET  /api/info'
        ]
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"Servidor Aiury rodando em http://localhost:{port}")
    print(f"Interface web:  http://localhost:{port}/")
    print(f"API endpoint:   http://localhost:{port}/api/classificar")
    print(f"Health check:   http://localhost:{port}/api/health")
    app.run(host='0.0.0.0', port=port, debug=True)
