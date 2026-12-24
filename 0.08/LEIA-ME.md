# Nox Shell 0.08 recuperado

Extraia a pasta inteira. No terminal do Windows, dentro dela, execute `py -3.13 Nox_0.py`. Experimente `help`, `version`, `set nome Nox`, `upper $nome` e `exit`. O núcleo usa a biblioteca padrão. Para testar a recuperação, execute `py -3.13 teste.py`.

O comando ai requer `py -3.13 -m pip install google-genai` e acesso ao modelo configurado em modules/ai.py. Use a variável de ambiente GEMINI_API_KEY. Se você digitar uma chave no prompt do módulo original, ele a grava em texto simples. Não publique a chave. O comando cc requer GCC. Use arquivos e programas de confiança, pois cc, crun e run executam programas e rm exclui arquivos.

## Origem e limites

[Release v0.08](https://github.com/batatafritacomsal123aaa-boop/Nox_shell/releases/tag/v0.08), Nox_0.08.exe, SHA-256 verificado contra o GitHub
`e063ea2b8a46269e85ee110d192480c2d9b39c7b565c196e474ef6bc14f0b041`

Os cinco arquivos em modules e help.txt foram extraídos sem alterações do PyInstaller. Nox_0.py foi reconstruído com o bytecode CPython 3.13 e o código público da 0.05. Comentários, formatação e equivalência integral não são garantidos. A 0.09 não está incluída.

Diferenças deliberadas
- scan aceita apenas localhost e 127.0.0.1, mesmo que a ajuda original mencione outros destinos.
- O título no Windows usa SetConsoleTitleW para evitar interpretar texto como comando.
- O caminho da ajuda é calculado uma vez. A condição do histórico foi simplificada.
- LEIA-ME.md, teste.py e .gitignore foram acrescentados na recuperação.

Testes locais em Linux, Python 3.13. Sem validação do Windows, da API Gemini, da compilação em C ou de um novo executável. Preserve esta pasta como base antes de fazer novos ajustes.
