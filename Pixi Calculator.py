print('PIXI CALCULATOR')
print('-----------')
user = input('PILIH MODE: (1) +  (2) - | ')
print('-----------')
if user == '1':
    number1 = float(input('please enter your first number: '))
    print('<----------------------------------------------->')
    number2 = float(input('please enter your seccond number: '))
    print('<----------------------------------------------->')
    hasil = number1 + number2
    jawab = hasil
    print(jawab)

elif user == '2':
    number3 = float(input('please enter your first number: '))
    print('<----------------------------------------------->')
    number4 = float(input('please enter your seccond number: '))
    print('<----------------------------------------------->')
    hasil1 = number3 - number4
    jawab1 = hasil1
    print(jawab1)

else:
    print('INVALID')