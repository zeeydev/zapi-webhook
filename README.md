# Z-API Webhook Monitor

Este projeto é um webhook para receber e monitorar mensagens do Z-API do WhatsApp, incluindo texto, imagens, áudio, vídeo, documentos e outros tipos de mídia.

## Funcionalidades

- ✅ Recebe mensagens de texto, imagem, áudio, vídeo, documentos, contatos, localização e stickers
- ✅ Interface web para monitorar mensagens em tempo real
- ✅ Logs organizados por data
- ✅ Auto-refresh das mensagens
- ✅ Status do webhook em tempo real
- ✅ Responsivo para desktop e mobile

## Endpoints da API

### Webhook Principal
- **POST** `/api/zapi/receive` - Endpoint para receber mensagens do Z-API

### Monitoramento
- **GET** `/api/zapi/status` - Verifica status do webhook
- **GET** `/api/zapi/logs?date=YYYY-MM-DD` - Visualiza logs de uma data específica

## Como Configurar no Z-API

1. Acesse o painel administrativo do Z-API
2. Vá em "Opções" > "Editar Instância"
3. Configure a URL do webhook como: `https://seu-dominio.com/api/zapi/receive`
4. Salve as configurações

## Estrutura do Projeto

```
zapi-webhook/
├── src/
│   ├── routes/
│   │   ├── webhook.py      # Rotas do webhook
│   │   └── user.py         # Rotas de usuário (template)
│   ├── models/
│   │   └── user.py         # Modelos do banco (template)
│   ├── static/
│   │   └── index.html      # Interface web
│   ├── logs/               # Logs das mensagens (criado automaticamente)
│   └── main.py             # Arquivo principal
├── requirements.txt        # Dependências
└── README.md              # Esta documentação
```

## Desenvolvimento Local

1. Clone o projeto
2. Ative o ambiente virtual:
   ```bash
   source venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Execute o servidor:
   ```bash
   python src/main.py
   ```
5. Acesse: http://localhost:5000

## Deploy

Este projeto está configurado para deploy no Netlify ou outras plataformas que suportam Flask.

### Variáveis de Ambiente

Não são necessárias variáveis de ambiente específicas para o funcionamento básico.

## Tipos de Mensagem Suportados

- **Texto**: Mensagens de texto simples
- **Imagem**: Fotos com ou sem legenda
- **Áudio**: Mensagens de voz
- **Vídeo**: Vídeos com ou sem legenda
- **Documento**: PDFs, documentos, etc.
- **Contato**: Cartões de contato
- **Localização**: Coordenadas e endereços
- **Sticker**: Figurinhas
- **Reação**: Emojis de reação
- **Botões**: Respostas de botões interativos
- **Listas**: Respostas de listas de opções

## Logs

As mensagens são automaticamente salvas em arquivos JSON organizados por data no diretório `src/logs/`. Cada arquivo contém todas as mensagens recebidas naquele dia.

## Interface Web

A interface web permite:
- Visualizar mensagens por data
- Auto-refresh a cada 5 segundos
- Verificar status do webhook
- Ver detalhes completos de cada mensagem
- Design responsivo para mobile

## Segurança

- O webhook aceita apenas requisições HTTPS (conforme exigido pelo Z-API)
- Logs são salvos localmente no servidor
- Interface web protegida por CORS

## Suporte

Para dúvidas sobre a configuração do Z-API, consulte a documentação oficial: https://developer.z-api.io/

