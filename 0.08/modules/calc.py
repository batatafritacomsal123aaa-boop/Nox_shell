def calcular(partes):
    conta_nova = ''
    if len(partes) > 1:
        permitidos = '0123456789+-*/(). '
        conta = partes[1]
        for item in conta:
            if item in permitidos:
                conta_nova += item
        try:
            result = eval(conta_nova)
            print(result)
        except SyntaxError:
            print('Calc panic!: ')
            print(' invalid syntax')
        except ZeroDivisionError:
            print('Calc panic!: ')
            print(' division by zero')
    else:
        print('invalid argument: ')
        print(' you missed something?')