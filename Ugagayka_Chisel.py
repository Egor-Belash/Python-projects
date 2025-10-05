from random import *
print('Добро пожаловать в числовую угадайку')


def start():
    number = randint(1, 100)
    print('Введите число от 1 до 100')

    def is_valid(num):
        if num.isdigit() and 1 <= int(num) <= 100:
            return True
        else:
            return False

    counter = 0
    while True:
        num = input()
        if is_valid(num) == False:
            print('А может быть все-таки введем целое число от 1 до 100?')
        else:
            num = int(num)

        if num < number:
            print('Ваше число меньше загаданного, попробуйте еще разок')
            counter += 1
        elif num > number:
            print('Ваше число больше загаданного, попробуйте еще разок')
            counter += 1
        else:
            print('Вы угадали, поздравляем! Число попыток:', counter + 1)
            break

    def repeat():
        while True:
            print('Хотите сыграть еще? (да/нет)')
            n = input().lower()
            if n == 'да':
                start()
            else:
                print('Спасибо, что играли в числовую угадайку. Еще увидимся...')
                break
    repeat()
    
start()
