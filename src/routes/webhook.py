from flask import Blueprint, request, jsonify
from datetime import datetime
import json
import os

webhook_bp = Blueprint('webhook', __name__)

# Diretório para salvar logs das mensagens
LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
os.makedirs(LOGS_DIR, exist_ok=True)

@webhook_bp.route('/zapi/receive', methods=['POST'])
def receive_message():
    """
    Endpoint para receber mensagens do webhook Z-API
    """
    try:
        # Obter dados JSON da requisição
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data received"}), 400
        
        # Filtrar mensagens de grupo
        if data.get("isGroup"):
            phone = data.get("phone", "unknown")
            print(f"[{datetime.now()}] Mensagem de grupo ignorada de {phone}")
            return jsonify({"status": "ignored", "message": "Mensagem de grupo ignorada"}), 200
            
        # Filtrar mensagens arquivadas (se houver um campo para isso, o Z-API não tem por padrão, mas é bom prever)
        # O Z-API não envia um campo 'isArchive' diretamente no webhook de recebimento. 
        # Se essa funcionalidade for crucial, precisaria ser implementada na lógica de envio do Z-API ou inferida de outros dados.
        # Por enquanto, vou adicionar um placeholder para 'isArchive' caso o Z-API venha a ter.
        if data.get("isArchive"):
            phone = data.get("phone", "unknown")
            print(f"[{datetime.now()}] Mensagem arquivada ignorada de {phone}")
            return jsonify({"status": "ignored", "message": "Mensagem arquivada ignorada"}), 200
        
        # Adicionar timestamp para log
        data['received_at'] = datetime.now().isoformat()
        
        # Log da mensagem recebida
        log_message(data)
        
        # Processar diferentes tipos de mensagem
        message_type = get_message_type(data)
        
        response = {
            'status': 'success',
            'message': f'Mensagem {message_type} recebida com sucesso',
            'messageId': data.get('messageId'),
            'phone': data.get('phone'),
            'timestamp': data['received_at']
        }
        
        # Imprimir no console para debug
        print(f"[{datetime.now()}] Nova mensagem {message_type} de {data.get('phone', 'unknown')}")
        
        return jsonify(response), 200
        
    except Exception as e:
        error_response = {
            'status': 'error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }
        print(f"[{datetime.now()}] Erro ao processar webhook: {str(e)}")
        return jsonify(error_response), 500

def get_message_type(data):
    """
    Determina o tipo de mensagem baseado nos campos presentes
    """
    if 'text' in data:
        return 'texto'
    elif 'image' in data:
        return 'imagem'
    elif 'audio' in data:
        return 'áudio'
    elif 'video' in data:
        return 'vídeo'
    elif 'document' in data:
        return 'documento'
    elif 'contact' in data:
        return 'contato'
    elif 'location' in data:
        return 'localização'
    elif 'sticker' in data:
        return 'sticker'
    elif 'reaction' in data:
        return 'reação'
    elif 'buttonsResponseMessage' in data:
        return 'resposta de botão'
    elif 'listResponseMessage' in data:
        return 'resposta de lista'
    else:
        return 'desconhecido'

def log_message(data):
    """
    Salva a mensagem em arquivo de log
    """
    try:
        # Nome do arquivo baseado na data
        log_filename = f"messages_{datetime.now().strftime('%Y-%m-%d')}.json"
        log_filepath = os.path.join(LOGS_DIR, log_filename)
        
        # Ler logs existentes ou criar lista vazia
        if os.path.exists(log_filepath):
            with open(log_filepath, 'r', encoding='utf-8') as f:
                logs = json.load(f)
        else:
            logs = []
        
        # Adicionar nova mensagem
        logs.append(data)
        
        # Salvar de volta no arquivo
        with open(log_filepath, 'w', encoding='utf-8') as f:
            json.dump(logs, f, ensure_ascii=False, indent=2)
            
    except Exception as e:
        print(f"Erro ao salvar log: {str(e)}")

@webhook_bp.route('/zapi/logs', methods=['GET'])
def get_logs():
    """
    Endpoint para visualizar logs das mensagens recebidas
    """
    try:
        date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
        log_filename = f"messages_{date}.json"
        log_filepath = os.path.join(LOGS_DIR, log_filename)
        
        if not os.path.exists(log_filepath):
            return jsonify({'messages': [], 'date': date}), 200
        
        with open(log_filepath, 'r', encoding='utf-8') as f:
            logs = json.load(f)
        
        return jsonify({
            'messages': logs,
            'date': date,
            'total': len(logs)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@webhook_bp.route('/zapi/status', methods=['GET'])
def webhook_status():
    """
    Endpoint para verificar status do webhook
    """
    return jsonify({
        'status': 'active',
        'message': 'Webhook Z-API está funcionando',
        'timestamp': datetime.now().isoformat(),
        'endpoints': {
            'receive': '/api/zapi/receive',
            'logs': '/api/zapi/logs',
            'status': '/api/zapi/status'
        }
    }), 200

