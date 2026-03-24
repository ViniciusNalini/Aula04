def classificar(idade):
    if idade < 12:
        return 'Criança'
    elif idade <= 17:
        return 'Adolescente'
    else:
        return 'Adulta'

i = int(input('>>>'))
print(f'Idade {i} - {classificar(i)}')    