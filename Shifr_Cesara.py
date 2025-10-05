
whats_direction = input('Что будем делать? (шифровать, дешифровать)\n').lower()
while whats_direction != 'дешифровать' and whats_direction != 'шифровать':
    whats_direction = input('Что-то не то ты ввёл. Напиши "шифровать" либо "дешифровать". \n').lower()

whats_language = input('На каком языке будем работать? (русский, английский)\n').lower()
while whats_language != 'русский' and whats_language != 'английский':
    whats_language = input('Что-то не то ты ввёл. Напиши "русский" либо "английский". \n').lower()

whats_step = input('На сколько символовов мы сдвигаем буквы по алфавиту? Ответ напиши числом. \n')
while whats_step.isdigit() != True:
    whats_step = input('Что-то не то ты ввёл. Напиши число. \n')

whats_text = input('Какой текст нужно использовать сейчас? \n')
while whats_text.isspace() == True:
    whats_text = input('Что-то не то ты ввёл. Введи текст. \n')

def caesar(direction, language, step, text):
    if direction == 'дешифровать':
        if language == 'английский':
                stroka = ''
                for c in text:                                  
                    if c.islower():                     #строчные буквы
                        decryption = ord(c) - int(step)
                        if decryption < 97:
                            decryption += 26
                        stroka += chr(decryption)
                
                    elif c.isupper():                   #прописные буквы
                        decryption = ord(c) - int(step)
                        if decryption < 65:
                            decryption += 26
                        stroka += chr(decryption)
                    elif c == ' ':
                        stroka += ' '
                    else:
                        stroka += c
                print(stroka)
        elif language == 'русский':
            stroka = ''
            for c in text:                                  
                if c.islower():                     #строчные буквы
                    decryption = ord(c) - int(step)
                    if decryption < 1072:
                        decryption += 32 #без буквы ё
                    stroka += chr(decryption)
            
                elif c.isupper():                   #прописные буквы
                    decryption = ord(c) - int(step)
                    if decryption < 1040:
                        decryption += 32
                    stroka += chr(decryption)
                elif c == ' ':
                    stroka += ' '
                else:
                    stroka += c
            print(stroka)

    elif direction == 'шифровать':  
        if language == 'английский':
            stroka = ''
            for c in text:
                if c.islower():                     #строчные буквы
                    decryption = ord(c) + int(step)
                    if decryption > 122:
                        decryption -= 26
                    stroka += chr(decryption)
                
                elif c.isupper():                   #прописные буквы
                    decryption = ord(c) + int(step)
                    if decryption > 90:
                        decryption -= 26
                    stroka += chr(decryption)
                else:
                    stroka += c
            print(stroka)    
        elif language == 'русский':
            stroka = ''
            for c in text:                                  
                if c.islower():                     #строчные буквы
                    decryption = ord(c) + int(step)
                    if decryption > 1103:
                        decryption -= 32            #без буквы ё
                    stroka += chr(decryption)
            
                elif c.isupper():                   #прописные буквы
                    decryption = ord(c) + int(step)
                    if decryption > 1071:
                        decryption -= 32
                    stroka += chr(decryption)
                elif c == ' ':
                    stroka += ' '
                else:
                    stroka += c
            print(stroka)

caesar(whats_direction, whats_language, whats_step, whats_text)
            





