cor_atual = 'default'
cores = [
    'black',
    'red',
    'green',
    'yellow',
    'blue',
    'magenta',
    'cyan',
    'white',
    'gray',
    'grey',
    'brightred',
    'brightgreen',
    'brightyellow',
    'brightblue',
    'brightmagenta',
    'brightcyan',
    'brightwhite',
    'reset',
    'default'
]

def cor_nox():
    print('\033[96m', end='')
def restaurar_cor():
    mudar_cor(['color', cor_atual])
def mudar_cor(partes):
    global cor_atual
    if len(partes) > 1:
        if partes[1] in cores:
            cor_atual = partes[1]
        match partes[1]:
            case 'black':
                print('\033[30m', end='')
            case 'red':
                print('\033[31m', end='')
            case 'green':
                print('\033[32m', end='')
            case 'yellow':
                print('\033[33m', end='')
            case 'blue':
                print('\033[34m', end='')
            case 'magenta':
                print('\033[35m', end='')
            case 'cyan':
                print('\033[36m', end='')
            case 'white':
                print('\033[37m', end='')
            case 'gray' | 'grey':
                print('\033[90m', end='')
            case 'brightred':
                print('\033[91m', end='')
            case 'brightgreen':
                print('\033[92m', end='')
            case 'brightyellow':
                print('\033[93m', end='')
            case 'brightblue':
                print('\033[94m', end='')
            case 'brightmagenta':
                print('\033[95m', end='')
            case 'brightcyan':
                print('\033[96m', end='')
            case 'brightwhite':
                print('\033[97m', end='')
            case 'reset' | 'default':
                print('\033[0m', end='')
            case _:
                print('invalid color')
    else:
        for cor in cores:
            print(cor)

        print('"default" sets the text to the default color; the same applies to "reset".')