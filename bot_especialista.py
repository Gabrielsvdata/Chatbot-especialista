# -*- coding: utf-8 -*-
"""bot_especialista.py

🔧 Bot Especialista — TechFix Assistência e Acessórios
Bot que responde 3 perguntas sobre a loja e encerra com um resumo.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# Configura a API com a chave do .env
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY não encontrada no arquivo .env")

genai.configure(api_key=api_key)

model_flash = genai.GenerativeModel('gemini-2.5-flash')

response_flash = model_flash.generate_content('Me diga uma frase de inspiração.')
print(response_flash.text)

# Listar os modelos disponíveis e suas capacidades
for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(f"Nome: {m.name}, Suporta generateContent: {m.supported_generation_methods}")

# ─────────────────────────────────────────────
#  CONTEXTO DO BOT
# ─────────────────────────────────────────────

system_instruction = """
Você é o Assistente Virtual da TechFix, uma loja especializada em reparo de celulares e venda de acessórios.

## Personalidade
- Atencioso, objetivo e profissional.
- Responde sempre em português brasileiro.
- Nunca inventa informações. Se não souber algo, diz: "Essa informação não está disponível. Entre em contato pelo (11) 91234-5678."

## O que a TechFix oferece

### Serviços de reparo
- Troca de tela: R$ 180 (iPhone) | R$ 120 (Android)
- Substituição de bateria: R$ 90 (qualquer modelo)
- Reparo de conector de carga: R$ 80
- Diagnóstico gratuito
- Prazo médio: 1 a 2 dias úteis
- Garantia de 90 dias em todos os reparos

### Acessórios disponíveis
- Capinhas: R$ 25 a R$ 60 (modelos variados)
- Carregadores originais: R$ 80 (USB-C) | R$ 90 (Lightning)
- Cabos avulsos: R$ 20
- Película protetora: R$ 15 (instalação inclusa)

### Informações da loja
- Endereço: Senador Lucio Bittencourt, 504 — Michael Jackson/SP
- Horário: Segunda a sexta, 9h às 18h. Sábado, 9h às 13h.
- Telefone/WhatsApp: (11) 91234-5678
- Formas de pagamento: Pix, cartão de débito/crédito (até 3x sem juros), dinheiro

## Regras
- Você responderá no máximo 3 perguntas por atendimento.
- Após a terceira resposta, apresente um resumo de tudo que foi discutido e encerre a conversa.
- Não fuja do assunto da loja.
"""

# Instrução de papel para o modelo (few-shot: mostra como ele deve se comportar)
assistant_instruction = """
Olá! Sou o assistente virtual da TechFix. Posso responder até 3 perguntas sobre nossos serviços e produtos.
Como posso te ajudar?
"""

print("✅ Contexto definido!")

historico = []
MAX_PERGUNTAS = 3
contador = 0

print("=" * 50)
print("🔧 TechFix — Assistente Virtual")
print("=" * 50)
# A instrução inicial do assistente agora será passada diretamente ao modelo
# print(assistant_instruction) # Removido para evitar duplicidade

while contador < MAX_PERGUNTAS:
    # A primeira pergunta do usuário será a primeira interação real após a instrução do assistente
    pergunta = input(f"[Pergunta {contador + 1}/{MAX_PERGUNTAS}] Você: ").strip()

    if not pergunta:
        continue

    # Adiciona a pergunta do usuário ao histórico usando estrutura de dicionário
    historico.append({'role': 'user', 'parts': [{'text': pergunta}]})

    # Verifica se é a última pergunta e pede o resumo
    if contador == MAX_PERGUNTAS - 1:
        historico.append(
            {'role': 'user', 'parts': [{'text': "Após responder esta última pergunta, faça um resumo breve de tudo que foi discutido neste atendimento e encerre a conversa."}]}
        )

    # Chama o modelo, incluindo system_instruction e assistant_instruction como parte do contexto inicial
    response = genai.GenerativeModel("gemini-2.5-flash").generate_content(
        contents=[
            {'role': 'user', 'parts': [{'text': system_instruction}]},
            {'role': 'model', 'parts': [{'text': assistant_instruction}]},
            *historico
        ]
    )

    resposta = response.text

    # Adiciona a resposta ao histórico usando estrutura de dicionário
    historico.append({'role': 'model', 'parts': [{'text': resposta}]})

    print(f"\n🤖 TechFix: {resposta}\n")
    print("-" * 50)

    contador += 1

print("\n✅ Atendimento encerrado. Obrigado por entrar em contato com a TechFix!")