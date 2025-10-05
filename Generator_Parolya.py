from random import *
digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_.'
chars = ''

num = input('Введите количество генерируемых паролей \n')
length = input('Введите длину пароля\n')
vkldig = input('Включать ли цифры?\n')
vklprop = input('Включать ли прописные буквы?\n')
vklstroch = input('Включать ли строчные буквы?\n')
vklsimv = input('Включать ли символы?\n')
isklsimv = input('Исключать ли неоднозначные символы?\n')

if vkldig.lower() == 'да':
    chars += digits
if vklprop.lower() == 'да':
    chars += uppercase_letters
if vklstroch == 'да':
    chars += lowercase_letters
if vklsimv == 'да':
    chars += punctuation
if isklsimv == 'да':
    for c in 'il1Lo0O':
      chars.replace(c, '')
      
def generate_password(length, chars):
    password = ''
    for i in range(int(length)):
        password += choice(chars)
    print('Ваш пароль:', password)

for i in range(int(num)):
    generate_password(length, chars)