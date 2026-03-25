# 🔧 Bot Especialista — TechFix Assistência e Acessórios

## 📋 Descrição do Projeto

O **Bot Especialista da TechFix** é um assistente virtual inteligente desenvolvido usando a **API Google Generative AI (Gemini 2.5 Flash)**, especializado em responder perguntas sobre serviços de reparo de celulares e venda de acessórios.

O bot foi projetado para:
- ✅ Responder até **3 perguntas** por atendimento
- ✅ Fornecer informações precisas sobre serviços e produtos
- ✅ Apresentar um resumo ao final da interação
- ✅ Manter um histórico de conversas estruturado
- ✅ Nunca inventar informações, apenas responder com base no conhecimento pré-programado

---

## 🎯 Características Principais

### 1. **Inteligência Artificial com Gemini 2.5 Flash**
   - Modelo de IA rápido e eficiente
   - Respostas em português brasileiro natural
   - Compreensão contextual de perguntas

### 2. **Limite de Perguntas Controlado**
   - Máximo de 3 perguntas por sessão
   - Garante atendimento objetivo e focado
   - Resumo automático ao final

### 3. **Histórico de Conversas**
   - Mantém contexto entre respostas
   - Estrutura em formato de dicionário
   - Permite rastreamento de toda a conversa

### 4. **Segurança**
   - Chave da API armazenada em `.env`
   - Nunca expostas no código fonte
   - Arquivo `.gitignore` protege dados sensíveis

---

## 📁 Estrutura do Projeto

```
aula IA/
├── bot_especialista.py       # Script principal do bot
├── .env                        # Variáveis de ambiente (API KEY)
├── requirements.txt            # Dependências do projeto
├── .gitignore                  # Arquivos ignorados pelo Git
└── README.md                   # Este arquivo
```

---

## 🏗️ Blocos Principais do Código

### **Bloco 1: Importações e Configuração (Linhas 1-19)**

```python
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)
```

**Função:**
- Carrega variáveis de ambiente do arquivo `.env`
- Configura a autenticação com a API Google
- Valida se a chave API está disponível

---

### **Bloco 2: Teste da API e Listagem de Modelos (Linhas 22-29)**

```python
model_flash = genai.GenerativeModel('gemini-2.5-flash')
response_flash = model_flash.generate_content('Me diga uma frase de inspiração.')
print(response_flash.text)

for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(f"Nome: {m.name}, Suporta generateContent: ...")
```

**Função:**
- Verifica se a API está funcionando
- Exibe uma frase de inspiração
- Lista todos os modelos disponíveis na API

---

### **Bloco 3: Instruções do Sistema (Linhas 35-74)**

```python
system_instruction = """
Você é o Assistente Virtual da TechFix...
"""
```

**Conteúdo:**
- **Personalidade:** Profissional, objetivo, em português
- **Serviços:** Descrição dos reparos com preços
- **Acessórios:** Produtos disponíveis
- **Informações da Loja:** Endereço, horário, contato
- **Regras:** Máximo 3 perguntas, resumo ao final

---

### **Bloco 4: Instrução Inicial do Assistente (Linhas 77-80)**

```python
assistant_instruction = """
Olá! Sou o assistente virtual da TechFix...
"""
```

**Função:**
- Mensagem de boas-vindas
- Define o tom da conversa
- Enuncia o limite de 3 perguntas

---

### **Bloco 5: Variáveis de Controle (Linhas 85-88)**

```python
historico = []
MAX_PERGUNTAS = 3
contador = 0
```

**Função:**
- Inicializa lista vazia para histórico
- Define limite de perguntas
- Inicia contador em zero

---

### **Bloco 6: Loop Principal de Interação (Linhas 93-130)**

```python
while contador < MAX_PERGUNTAS:
    pergunta = input(f"[Pergunta {contador + 1}/{MAX_PERGUNTAS}] Você: ").strip()
    
    historico.append({'role': 'user', 'parts': [{'text': pergunta}]})
    
    if contador == MAX_PERGUNTAS - 1:
        historico.append({...resumo...})
    
    response = genai.GenerativeModel("gemini-2.5-flash").generate_content(...)
    resposta = response.text
    
    historico.append({'role': 'model', 'parts': [{'text': resposta}]})
    print(f"\n🤖 TechFix: {resposta}\n")
    
    contador += 1
```

**Fluxo:**
1. Recebe pergunta do usuário
2. Adiciona ao histórico
3. Se for a 3ª pergunta, solicita resumo
4. Envia tudo para o modelo Gemini
5. Exibe resposta
6. Incrementa contador

---

## 🚀 Como Usar

### **Pré-requisitos**
- Python 3.8+
- Conta Google Cloud com acesso à API Generative AI
- Uma chave API válida

### **Instalação**

1. **Clone ou navegue até o diretório do projeto:**
   ```bash
   cd "C:\Users\gabri\Área de Trabalho\aula IA"
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure o arquivo `.env`:**
   ```
   GOOGLE_API_KEY=sua_chave_aqui
   ```

### **Executar o Bot**

```bash
python bot_especialista.py
```

**Exemplo de Interação:**

```
==================================================
🔧 TechFix — Assistente Virtual
==================================================
[Pergunta 1/3] Você: Qual é o preço da troca de tela do iPhone?

🤖 TechFix: A troca de tela para iPhone custa R$ 180. O prazo é de 1 a 2 dias 
úteis e o serviço possui garantia de 90 dias.

--------------------------------------------------
[Pergunta 2/3] Você: Vocês têm carregadores originais?

🤖 TechFix: Sim! Temos carregadores originais: R$ 80 (USB-C) e R$ 90 (Lightning).

--------------------------------------------------
[Pergunta 3/3] Você: Vocês abrem aos sábados?

🤖 TechFix: Sim, abertos aos sábados de 9h às 13h. 
[RESUMO GERADO AUTOMATICAMENTE]

✅ Atendimento encerrado.
```

---

## 📦 Dependências

### `requirements.txt`
```
google-generativeai    # SDK da API Generative AI do Google
python-dotenv          # Carrega variáveis de ambiente
```

### Instalação Manual
```bash
pip install google-generativeai python-dotenv
```

---

## 🔐 Configuração de Variáveis de Ambiente

O projeto usa um arquivo `.env` para armazenar a chave da API:

### `.env`
```
GOOGLE_API_KEY=sua_chave_api_aqui
```

**⚠️ SEGURANÇA:**
- Nunca commite o arquivo `.env`
- Está incluído no `.gitignore`
- A chave não aparece no código fonte

---

## 🧪 Testes e Validação

### **Teste 1: Verificação da API**
```python
# Bloco de teste automático
model_flash = genai.GenerativeModel('gemini-2.5-flash')
response_flash = model_flash.generate_content('Me diga uma frase de inspiração.')
print(response_flash.text)  # Deve exibir uma frase de inspiração
```

**Resultado esperado:** Uma frase motivacional em português

---

### **Teste 2: Listagem de Modelos**
```python
for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(f"Nome: {m.name}, Suporta generateContent: ...")
```

**Resultado esperado:** Lista de modelos disponíveis (ex: gemini-2.5-flash, gemini-pro, etc.)

---

### **Teste 3: Validação da Chave API**
```python
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY não encontrada no arquivo .env")
```

**Resultado esperado:** Se não houver `.env`, erro claro indicando o problema

---

### **Teste 4: Limite de Perguntas**
- Execute o script e responda 3 perguntas
- Após a 3ª pergunta, deve aparecer um resumo automático
- Depois, o programa encerra

---

## 📊 Fluxo de Funcionamento

```
┌─────────────────────────────────────────┐
│   INICIALIZAÇÃO DO BOT                  │
├─────────────────────────────────────────┤
│  1. Carrega arquivo .env                │
│  2. Configura API Google                │
│  3. Testa conexão (frase inspiração)    │
│  4. Lista modelos disponíveis           │
└─────────────────────────┬───────────────┘
                          │
                          ▼
        ┌─────────────────────────────────┐
        │  LOOP DE ATENDIMENTO (MAX 3x)  │
        ├─────────────────────────────────┤
        │  1. Recebe pergunta do usuário  │
        │  2. Valida entrada (não vazia)  │
        │  3. Adiciona ao histórico       │
        │  4. Se 3ª pergunta → pede resumo│
        │  5. Envia para Gemini 2.5       │
        │  6. Recebe resposta             │
        │  7. Exibe resposta              │
        │  8. Incrementa contador         │
        └─────────────────────────────────┘
                          │
                          ▼
              ┌──────────────────────┐
              │ CONTADOR >= 3?       │
              ├──────────────────────┤
              │   NÃO → Volta ao loop│
              │   SIM → Encerra      │
              └──────────────────────┘
```

---

## 🏪 Informações da TechFix

### Serviços de Reparo
| Serviço | Preço | Garantia |
|---------|-------|----------|
| Troca de tela (iPhone) | R$ 180 | 90 dias |
| Troca de tela (Android) | R$ 120 | 90 dias |
| Substituição de bateria | R$ 90 | 90 dias |
| Reparo de conector de carga | R$ 80 | 90 dias |
| Diagnóstico | Gratuito | - |

**Prazo:** 1 a 2 dias úteis

### Acessórios
| Produto | Preço |
|---------|-------|
| Capinhas | R$ 25 a R$ 60 |
| Carregador USB-C | R$ 80 |
| Carregador Lightning | R$ 90 |
| Cabos avulsos | R$ 20 |
| Película protetora | R$ 15 |

### Contato
- 📍 **Endereço:** Senador Lucio Bittencourt, 504 — Michael Jackson/SP
- 🕐 **Horário:** Seg-Sex: 9h-18h | Sábado: 9h-13h
- 📱 **Telefone/WhatsApp:** (11) 91234-5678
- 💳 **Pagamento:** Pix, débito/crédito (até 3x), dinheiro

---

## 🔧 Troubleshooting

### Erro: `ModuleNotFoundError: No module named 'google'`
```bash
pip install google-generativeai
```

### Erro: `GOOGLE_API_KEY não encontrada`
- Verifique se o arquivo `.env` existe
- Confirme que tem a variável `GOOGLE_API_KEY=...`

### Erro: `ModuleNotFoundError: No module named 'dotenv'`
```bash
pip install python-dotenv
```

---

## 📝 Arquivos do Projeto

| Arquivo | Descrição |
|---------|-----------|
| `bot_especialista.py` | Script principal (159 linhas) |
| `.env` | Chave da API (não incluído no Git) |
| `requirements.txt` | Dependências do Python |
| `.gitignore` | Arquivos ignorados pelo Git |
| `README.md` | Documentação (este arquivo) |

---

## 🎓 Conceitos Aprendidos

✅ **API Integration** — Integração com Google Generative AI  
✅ **Environment Variables** — Gerenciamento seguro de chaves  
✅ **Conversation History** — Manutenção de contexto em diálogos  
✅ **Input Validation** — Validação de entradas do usuário  
✅ **Loop Control** — Controle de fluxo com contadores  
✅ **Error Handling** — Tratamento de erros  
✅ **Security Best Practices** — Proteção de dados sensíveis  

---

## 📄 Licença

Este projeto é de uso educacional.

---

**Desenvolvido com ❤️ para a aula de IA**  
*Data: 25 de março de 2026*
# Chatbot-especialista
# Chatbot-especialista
