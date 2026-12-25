def shell_panic(mensagem):
    print('\033[96m', end='')
    print('Shell Panic!:')
    print(' ' + mensagem)
    print('\033[0m', end='')
import sys

comandos = ['version', 'help', 'exit', 'clear', 'ping', 'time', 'uptime', 'sysinfo', 'sys', 'os', 'echo', 'upper', 'lower', 'sleep', 'length', 'reverse', 'whoami', 'nexus', 'cwd', 'cd', 'ls', 'mkdir', 'color', 'touch', 'cat', 'write', 'append', 'rm', 'title', 'date', 'history', 'ip', 'stopwatch', 'web', 'ai', 'calc', 'set', 'get', 'run', 'vars', 'cc', 'open', 'hash', 'scan', 'anti', 'emsi', 'fetch', 'noxfetch', 'qr', 'qrcode', 'boot', 'pendrive', 'c-update', 'check', 'update']
cores = [
    'black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white',
    'gray', 'brightred', 'brightgreen', 'brightyellow', 'brightblue',
    'brightmagenta', 'brightcyan', 'brightwhite', 'default, reset'
]
usuario = 'User'
titulo = 'Nox'
try:
    from modules.color import mudar_cor, cor_nox, restaurar_cor
    from modules.sysinfo import mostrar_sysinfo
    from modules.calc import calcular
    from modules import animacao
except ModuleNotFoundError:
    shell_panic('Modules not found!')
    sys.exit()
import difflib
import json
import urllib.parse
import urllib.request
import psutil
import ctypes
import qrcode
import base64
import hashlib
import os
import socket
import time
from datetime import datetime
import platform
import getpass
import subprocess
import requests
import shutil
import webbrowser

versão_atual = 1.2
REPO_GITHUB = "batatafritacomsal123aaa-boop/Nox_shell"
sinfo = platform.system()
sinfo2 = platform.release()
sinfo3 = platform.machine()
sinfo4 = platform.processor()
sinfo5 = platform.python_version()
sinfo6 = socket.gethostname()
sinfo7 = os.cpu_count()
sinfo8 = shutil.disk_usage('.')
sinfo9 = sys.executable

if getattr(sys, 'frozen', False):
    pasta_nox = os.path.dirname(sys.executable)
else:
    pasta_nox = os.path.dirname(os.path.abspath(__file__))
memoria = os.path.join(pasta_nox, 'memoria.txt')
if os.path.exists(memoria):
    with open(memoria, 'r') as arquivo:
        linhas = arquivo.readlines()
        if len(linhas) > 0:
            usuario = linhas[0].strip()
        if len(linhas) > 1:
            titulo = linhas[1].strip()


if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))
help_file = os.path.join(base_path, 'help.txt')

def limpar():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
def ativar_cores():
    if os.name == 'nt':
        os.system('')
def definir_titulo():
    if os.name == 'nt':
        import ctypes
        ctypes.windll.kernel32.SetConsoleTitleW(titulo)
    else:
        print('\033]0;' + titulo + '\007', end='')

def completar(texto, estado):
    opcoes = [cmd for cmd in comandos if cmd.startswith(texto)]
    if estado < len(opcoes):
        return opcoes[estado]
    return None

def resolver_texto(texto, variaveis):
    if texto.startswith('$'):
        try:
            nome = texto[1:]
            return variaveis[nome]
        except KeyError:
            print('Text panic!: ')
            print('this variable does not exist')
            return None
    return texto

def abrir(caminho):
    if os.name == 'nt':
        os.startfile(caminho)
    elif os.name == 'posix':
        subprocess.Popen(['xdg-open', caminho])
    else:
        print('OS:')
        print(' Open is not supported on this system!')

def checar_update():
    url = f"https://api.github.com/repos/{REPO_GITHUB}/releases/latest"
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        dados = r.json()
        ultima_versao = dados["tag_name"]
        link_release = dados["html_url"]

        if ultima_versao != versão_atual:
            print(f"New version available: {ultima_versao} (current: {versão_atual})")
            baixar = input("Open download page? (y/n): ").lower()
            if baixar == 'y':
                webbrowser.open(link_release)
        else:
            print("Nox is already up to date!")
    except requests.exceptions.RequestException:
        print("Could not check for updates (offline or GitHub unavailable).")

definir_titulo()
print("Type 'help' to see the available commands existing in this version (nox-1.2) \
")
ativar_cores()
up = time.perf_counter()
history = []
variaveis = {}
while True:
    try:
        cor_nox()
        print('[NOX]', end=' ')
        restaurar_cor()
        print(usuario + '@' + os.getcwd(), end=' ')
        cor_nox()
        print('> :', end=' ')
        restaurar_cor()
        comando = input()
    except KeyboardInterrupt:
        print('\nCanceled:')
        print(' fascinating decision')
        continue
    comando = comando.strip()
    partes = comando.split(' ', 1)
    if comando != '':
        history.append(comando)
    comando = partes[0].lower()
    match comando:
        case 'version':
            print(' Nox V: 1')
        case 'help':
            try:
                print('\033[96m', end='')
                with open(help_file, 'r') as arquivo:
                    conteudo = arquivo.read()
                    print(conteudo)
                print('\033[0m', end='')
            except FileNotFoundError:
                shell_panic('There are missing dependencies in Nox! help.txt has disappeared')
        case 'exit':
            print('leaving...')
            time.sleep(0.6)
            break
        case 'clear':
            print('Charging...')
            time.sleep(0.3)
            limpar()
        case 'ping':
            print('pong')
        case 'time':
            hours = datetime.now().strftime('%H:%M:%S')
            print(' ' + hours)
        case 'uptime':
            print(time.perf_counter() - up)
        case 'sys' | 'os' | 'sysinfo':
            mostrar_sysinfo()
        case 'echo':
            if len(partes) > 1:
                texto = resolver_texto(partes[1], variaveis)
                if texto is not None:
                    print(texto)
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'upper':
            if len(partes) > 1:
                texto = resolver_texto(partes[1], variaveis)
                if texto is not None:
                    print(texto.upper())
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'lower':
            if len(partes) > 1:
                texto = resolver_texto(partes[1], variaveis)
                if texto is not None:
                    print(texto.lower())
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'sleep':
            try:
                if len(partes) > 1:
                    tempo = float(partes[1])
                    time.sleep(tempo)
                else:
                    print('invalid argument:')
                    print(' you missed something?')
            except ValueError:
                print('ValueError:')
                print(' try numbers next time!')
            except OverflowError:
                print('OverFlowError:')
                print(' infinit? hell nah')
        case 'length':
            if len(partes) > 1:
                texto = resolver_texto(partes[1], variaveis)
                if texto is not None:
                    tamanho = len(texto)
                    print(tamanho)
                    print(texto)
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'reverse':
            if len(partes) > 1:
                texto = resolver_texto(partes[1], variaveis)
                if texto is not None:
                    texto = texto[::-1]
                    print(texto)
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'whoami':
            print(getpass.getuser())
        case 'nexus':
            if len(partes) > 1:
                with open(memoria, 'w') as arquivo:
                    usuario = partes[1]
                    arquivo.write(usuario + '\n')
                    arquivo.write(titulo)
                    print('User successfully changed!')
            else:
                print(usuario)
        case 'cwd':
            sla = os.getcwd()
            print(sla)
        case 'cd':
            if len(partes) > 1:
                try:
                    if partes[1] == 'home':
                        os.chdir(os.path.expanduser(r'~\Desktop'))
                    else:
                        os.chdir(partes[1])
                except FileNotFoundError:
                    print('File not found')
                except NotADirectoryError:
                    print('not a directory')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'ls':
           arc = os.listdir()
           for item in arc:
                if os.path.isdir(item):
                    print('[DIR] ' + item)
                else:
                    print('[FILE] ' + item)
        case 'mkdir':
            try:
                if len(partes) > 1:
                    os.mkdir(partes[1])
                    print('Directory successfully created!')
                else:
                    print('invalid argument:')
                    print(' you missed something?')
            except FileExistsError:
                print('Path already exists')
        case 'color':
            mudar_cor(partes)
        case 'touch':
            if len(partes) > 1:
                try:
                    with open(partes[1], 'x') as arquivo:
                        print('File created with 0 errors!')
                except FileExistsError:
                    print('File already exists')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'cat':
            try:
                if len(partes) > 1:
                    with open(partes[1], 'r') as arquivo:
                        conteudo = arquivo.read()
                        print(conteudo)
                else:
                    print('invalid argument:')
                    print(' you missed something?')
            except FileNotFoundError:
                print('File not exists')
        case 'write':
            if len(partes) > 1:
                texto = input('Text > :')
                try:
                    with open(partes[1], 'w') as arquivo:
                        arquivo.write(texto)
                        print('File successfully changed!')
                except PermissionError:
                    print('OS:')
                    print(' You do not have permission for that!')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'append':
            if len(partes) > 1:
                texto = input('Text > : ')
                try:
                    with open(partes[1], 'a') as arquivo:
                        arquivo.write('\n' + texto)
                        print('File successfully changed!')
                except PermissionError:
                    print('OS:')
                    print(' You do not have permission for that!')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'rm':
            if len(partes) > 1:
                try:
                    os.remove(partes[1])
                    print('File successfully deleted!')
                except FileNotFoundError:
                    print('File not found')
                except PermissionError:
                    print('OS:')
                    print(' You do not have permission for that!')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'title':
            if len(partes) > 1:
                titulo = partes[1]
                with open(memoria, 'w') as arquivo:
                    arquivo.write(usuario + '\n')
                    arquivo.write(titulo)
                    definir_titulo()
                    print('Title successfully changed!')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'date':
            data = datetime.now().strftime('%d/%m/%Y')
            print(data)
        case 'history':
            num = 1
            for bibi in history:
                print(str(num) + ' ' + bibi)
                num += 1
        case 'run':
            try:
                if len(partes) > 1:
                    if os.name == 'nt':
                        execucao = partes[1].split()
                        subprocess.Popen(execucao, creationflags=subprocess.CREATE_NEW_CONSOLE)
                    else:
                        execucao = partes[1].split()
                        subprocess.Popen(execucao)
                else:
                    print('invalid argument:')
                    print(' you missed something?')
            except FileNotFoundError:
                print('Program not found')
            except OSError:
                print('OS:')
                print(' This file cannot be executed directly!')
        case 'stopwatch':
            inicio = time.perf_counter()
            input('Enter > : ')
            fim = time.perf_counter()
            resultado = fim - inicio
            print(f'{resultado:.2f}')
        case 'web':
            if len(partes) > 1:
                url = partes[1]
                if not (url.startswith('https://') or url.startswith('http://')):
                    url = 'https://' + url
                webbrowser.open(url)
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'ai':
            try:
                from modules.ai import iniciar_ai
                iniciar_ai()
            except ModuleNotFoundError:
                shell_panic('AI dependencies are missing! Nox AI mode is unavailable')
        case 'ip':
            try:
                hostname = socket.gethostname()
                ip = socket.gethostbyname(hostname)
                print('Hostname: ' + hostname)
                print('Local IP: ' + ip)
            except Exception as e:
                print('Network Error: ' + str(e))
        case 'calc':
            calcular(partes)
        case '':
            print('Fascinating input')
        case 'set':
            if len(partes) > 1:
                dados = partes[1].split(' ', 1)
                if len(dados) > 1:
                    variaveis[dados[0]] = dados[1]
                    print('Done!')
                else:
                    print('invalid argument:')
                    print(' you missed the value')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'get':
            if len(partes) > 1:
                try:
                    print(variaveis[partes[1]])
                except KeyError:
                    print('This variable does not exist!')
            else:
                print('invalid argument:')
                print(' you missed something')
        case 'vars':
            for nome, valor in variaveis.items():
                print(nome + ' = ' + valor)
        case 'open':
            try:
                if len(partes) > 1:
                    abrir(partes[1])
                else:
                    print('invalid argument:')
                    print(' you missed something')
            except FileNotFoundError:
                print('This file does not exist!')
            except PermissionError:
                print('OS:')
                print(' You do not have permission for that!')
        case 'cc':
            file = input('File: ')
            nome = file.removesuffix('.c') + '.exe'
            compilacao = subprocess.run(['gcc', file, '-o', nome])
            if compilacao.returncode == 0:
                print('Compilacao concluida! Executando...')
                subprocess.run(['.\\' + nome])
            else:
                print('A compilacao falhou!')
        case 'crun':
            file2 = input('File: ')
            if file2.endswith('.exe'):
                nome2 = file2
                subprocess.run(['.\\' + nome2])
            else:
                nome2 = file2 + '.exe'
                subprocess.run(['.\\' + nome2])
        case 'hash':
            if len(partes) > 1:
                texto = partes[1]
                resultado = hashlib.sha256(texto.encode()).hexdigest()
                print(resultado)
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'scan':
            if len(partes) > 1:
                if partes[1] not in ('127.0.0.1', 'localhost'):
                    print('Local diagnostics only. Use scan 127.0.0.1')
                    continue
                for porta in (21, 22, 80, 443):
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                        s.settimeout(0.5)
                        resultado = s.connect_ex(('127.0.0.1', porta))
                    if resultado == 0:
                        print(f'Porta {porta}: ABERTA')
                    else:
                        print(f'Porta {porta}: FECHADA')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'b64':
            if len(partes) > 1:
                sub = partes[1].split(' ', 1)
                if sub[0] == '-d' or sub[0] == 'd':
                    if len(sub) > 1:
                        try:
                            decodificado = base64.b64decode(sub[1]).decode('utf-8')
                            print(decodificado)
                        except Exception:
                            print('Error: Invalid Base64 string!')
                    else:
                        print('invalid argument: you missed the text to decode!')
                else:
                    try:
                        codificado = base64.b64encode(partes[1].encode()).decode('utf-8')
                        print(codificado)
                    except Exception:
                        print('Error encoding text!')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'anti' | 'emsi':
            y_n = input('This command will open an download on your web browser, you are sure? (y-n)')
            if y_n == 'y':
               print(r"""
A quick explanation:

1. Open the downloaded file.
2. Change the extraction destination from C:\EEK to D:\EEK
   (assuming D: is your flash drive).
3. Click Extract.
4. Open the EEK folder on your flash drive.
5. Run Start Scanner.exe.
6. Update the signature database before performing a scan.

Note: The free version is for non-commercial use only.
""")
               webbrowser.open("https://www.emsisoft.com/en/emergency-kit/download/")
            elif y_n == 'n':
                print('Sure')
            else:
                print("unknown input:")
                print("Try to be more obvious")
        case 'noxfetch' | 'fetch':
            total_bytes = sinfo8.total
            total_gb = total_bytes / (1024 ** 3)
            if len(partes) > 1:
                sistema = partes[1].strip().lower()
                if sistema in ('real', 'my', ''):
                    sistema = platform.system().lower()
            else:
                sistema = platform.system().lower()
            match sistema:
                    case 'windows' | 'win' | 'nt':
                        print('\033[36m', end='')
                        print(rf"""
██████████████  ██████████████              OS name: {sinfo}
██████████████  ██████████████              Release: {sinfo2}
██████████████  ██████████████              CPU: {sinfo4}
██████████████  ██████████████              CPU Threads: {sinfo7}
██████████████  ██████████████              Storage: {total_gb}
██████████████  ██████████████
██████████████  ██████████████

██████████████  ██████████████
██████████████  ██████████████
██████████████  ██████████████
██████████████  ██████████████
██████████████  ██████████████
██████████████  ██████████████
██████████████  ██████████████
                    """)
                    case 'linux' | 'tux':
                        print('\033[92m', end='')
                        print(rf"""
           ▄████████▄
         ▄████████████▄
        ████████████████                    OS name: {sinfo}
        ███  ████  █████                    Release: {sinfo2}
        ██ ▀▄ ██ ▄▀ ████                    CPU: {sinfo4}
        ███▄  ▀▀  ▄█████                    CPU Threads: {sinfo7}
       ▄███▀▀▄▄▄▄▀▀█████▄                   Storage: {total_gb}
      ▄███▀        ▀█████▄
     ▄███▀          ▀█████▄
    ▄███▀            ▀█████▄
   ▄████              ██████▄
  ▄█████              ███████▄
  ██████              ████████
  ▀██████▄          ▄████████▀
 ▄▄▄▀██████▄▄    ▄▄██████▀▄▄▄
██████▄▀██████████████▀▄██████
▀████████▄▀▀▀▀▀▀▀▀▀▀▄████████▀
  ▀▀▀▀▀▀▀            ▀▀▀▀▀▀▀
      """)
                    case 'darwin' | 'apple' | 'mac' | 'macos':
                        print(rf"""
                  ▄████
                ▄█████▀
               █████▀
               ▀▀▀
     ▄███████▄   ▄███████▄                  OS name: {sinfo}
   ▄███████████████████████▄                Release: {sinfo2}
  ███████████████████████▀                  CPU: {sinfo4}
 ██████████████████████▀                    CPU Threads: {sinfo7}
 ██████████████████████                     Storage: {total_gb}
 ██████████████████████▄
 ▀████████████████████████▄
  █████████████████████████▀
   ▀██████████████████████▀
    ▀████████████████████▀
      ▀█████▀▀▀▀▀▀█████▀
    """)
        case 'qr' | 'qrcode':
            if len(partes) > 1:
                codigo = partes[1]
                print("going to desktop and saving QR code...")
                idk = input("What would you like to name the file? (enter it without the extension): ")
                os.chdir(os.path.expanduser(r'~\Desktop'))
                img = qrcode.make(codigo)
                img.save(idk + '.png')
                print("QR code created successfully on Desktop")
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'boot' | 'pendrive':
            if os.name == 'nt':
                if ctypes.windll.shell32.IsUserAnAdmin() == 0:
                    print("You need to open Nox as an administrator")
                else:
                    USB = []
                    indice = 1
                    for p in psutil.disk_partitions():
                        if 'removable' in p.opts:
                            USB.append(p.device)
                    for item in USB:
                        print(indice, ':', item)
                        indice += 1
                    if not USB:
                        print("Error:")
                        print("No flash drive plugged in—how dare you try to format something that doesn't exist?")
                        continue
                    try:
                        sortudo = int(input('Which device will be formatted?: ')) - 1
                    except ValueError:
                        shell_panic('Critic Error! type numbers next time')
                        continue
                    if sortudo < 0 or sortudo >= len(USB):
                        shell_panic('Invalid device number!')
                        continue
                    letra = USB[sortudo].rstrip('\\')
                    certeza = input(f'Are you sure you want to format {letra}? EVERYTHING will be deleted (Y-N): ').lower()
                    if certeza == 'y':
                        print(' ')
                        resultado = subprocess.run(["format.com", letra, "/FS:exFAT", "/Q", "/Y"])
                        if resultado.returncode == 0:
                            onde = input('The device has been successfully formatted; would you like to open the Ventoy download link? Note: You can also use Rufus (type where): ').lower()
                            if onde == 'ventoy':
                                webbrowser.open("https://www.ventoy.net/en/download.html")
                            elif onde == 'rufus':
                                webbrowser.open("https://rufus.ie")
                            elif onde == 'no' or onde == 'não':
                                continue
                            else:
                                print("Try search on your browser")
                                webbrowser.open("https://google.com")
                        else:
                            print("Error, the operation has been canceled")
                    else:
                        print("Operation canceled")      

            else:
                print("Error formatting USB drive. Opening Microsoft, Distrowatch.com and Ventoy official website")
                webbrowser.open("https://www.ventoy.net/en/download.html")
                webbrowser.open("https://distrowatch.com")
                webbrowser.open("https://microsoft.com/software-download")
        case 'c-update' | 'check' | 'update':
            checar_update()
        case 'install':
            if len(partes) > 1:
                programa = partes[1]
                if os.name == 'nt':
                    try:
                        subprocess.run(['winget', 'install', programa, '--accept-package-agreements', '--accept-source-agreements'])
                    except FileNotFoundError:
                        winget = input("Winget doesn't exist, open official Microsoft github winget repository? (y-n): ").lower()
                        if winget == 'y':
                            webbrowser.open("https://github.com/microsoft/winget-cli/releases")
                        if winget == 'n':
                            continue
                        else:
                            print("unknown input")
                    except OSError as e:
                        print(f'Error running package manager: {e}')
                elif shutil.which('apt'):       # Ubuntu, Debian, Mint
                    subprocess.run(['sudo', 'apt', 'install', '-y', programa])
                elif shutil.which('pacman'):    # Arch, Manjaro
                    subprocess.run(['sudo', 'pacman', '-S', '--noconfirm', programa])
                elif shutil.which('dnf'):       # Fedora
                    subprocess.run(['sudo', 'dnf', 'install', '-y', programa])
                elif shutil.which('brew'):      # macOS
                    subprocess.run(['brew', 'install', programa])
                else:
                    print('No supported package manager found on this system.')
            else:
                print('invalid argument:')
                print(' you missed something?')
        case 'anim':
            if len(partes) > 1:
                escolha = partes[1].lower()
                if escolha == 'cube':
                    animacao.anim_cube()
                elif escolha == 'fire':
                    animacao.anim_fire()
                elif escolha == 'donut':
                    animacao.anim_donut()
                elif escolha == 'matrix':
                    animacao.anim_matrix()
                else:
                    print('Animations: cube, fire, donut, matrix')
            else:
                print('')
        case 'tr':
            if len(partes) > 1:
                args = partes[1].split(' ', 1)
                if len(args) == 2:
                    destino = args[0].lower()
                    texto = urllib.parse.quote(args[1])
                    url = f'https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl={destino}&dt=t&q={texto}'
                    try:
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        with urllib.request.urlopen(req, timeout=5) as resp:
                            dados = json.loads(resp.read().decode('utf-8'))
                            traducao = ''.join(trecho[0] for trecho in dados[0] if trecho[0])
                            print(f'[{destino}] {traducao}')
                    except Exception as e:
                        print(f'Error: {e}')
                    continue
            print('invalid argument:')
            print(' you missed something?')
        case _:
            sugestao = difflib.get_close_matches(comando, comandos, n=1, cutoff=0.6)
            print('> : invalid syntax')
            if sugestao:
                print("Did you mean '" + sugestao[0] + "'?")
