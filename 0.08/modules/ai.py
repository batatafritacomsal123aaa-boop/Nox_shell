import os
import sys
from google import genai

def carregar_api_key():
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    if getattr(sys, 'frozen', False):
        diretorio_base = os.path.dirname(sys.executable)
    else:
        diretorio_base = os.path.dirname(os.path.abspath(__file__))
    caminho_arquivo = os.path.join(diretorio_base, "gemini_key.txt")
    if os.path.exists(caminho_arquivo):
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key:
                return key
    print("\n[!] Chave da API do Gemini não encontrada.")
    key = input("Cole sua API Key do Gemini aqui: ").strip()
    if key:
        with open(caminho_arquivo, "w", encoding="utf-8") as f:
            f.write(key)
        print("[+] Chave salva em 'gemini_key.txt'!\n")
        return key
    else:
        print("[-] Nenhuma chave foi inserida.")
        return None

def iniciar_ai():
    if getattr(sys, 'frozen', False):
        # Quando for executável, pega o help.txt de dentro da memória do PyInstaller
        diretorio_base = sys._MEIPASS
    else:
        # Quando for script normal, sobe um nível a partir da pasta modules para achar a raiz
        diretorio_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    help_file = os.path.join(diretorio_base, 'help.txt')
    with open(help_file, 'r', encoding='utf-8') as arquivo:
        help_nox = arquivo.read()
        
    client = genai.Client(api_key=carregar_api_key())
    chat = client.chats.create(
        model="gemini-3.6-flash",
        config={
            "system_instruction": f"""
You are the AI assistant inside NOX shell.

NOX is a Python command-line shell.
You have access to the current NOX command documentation below.

NOX HELP:
{help_nox}

Always respond in the user language (the one he uses).
Respond in plain text only.
Do not use Markdown.
Do not use bold formatting, headings, tables or Markdown lists.
Do not generate, embed or request images.
Do not use image syntax.
Keep responses concise and terminal-friendly.
If the user asks about NOX commands, explain them using the NOX HELP documentation above.
If the user types a NOX command while inside AI mode, do not pretend to execute it.
Tell the user that commands cannot be executed inside AI mode.
Instruct the user to type 'exit' to leave AI mode, then type the command in the normal NOX prompt.
Show the exact command they should type.
If the user asks anything about the creator of Nox, just say that the creator is Brazilian and, currently, a minor; my name is Lucas, and I am 13 years old.
"""
        }
    )
    print('Nox AI mode:')
    print('gemini-3.6-flash')
    print("type 'exit' to return")
    while True:
        mensagem = input('You> ')
        if mensagem.lower() == 'exit':
            break
        else:
            try:
                response = chat.send_message(mensagem)
                print('AI>', response.text)
            except Exception:
                print('AI> The gemini-3.6-flash is currently experiencing high demand, try again later...')
                break