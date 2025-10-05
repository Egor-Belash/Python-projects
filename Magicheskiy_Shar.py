from tkinter import *
# root = Tk()
# root['bg'] = '#124'
# root.geometry('960x540')



# canvas = Canvas(root, height=300, width=250)
# canvas.pack()
# frame = Frame(root, bg='Blue')

# title = Label(frame, text='Хуй', bg='red')
# title.pack()
# btn = Button(frame, text='Задай вопрос и нажми', bg='white')
# btn.pack()
# root.mainloop()
from random import *
answers = ['Бесспорно', 'Мне кажется - да', 'Пока неясно, попробуй снова',	'Даже не думай',
'Предрешено', 'Вероятнее всего',	'Спроси позже',	'Мой ответ - нет',
'Никаких сомнений', 'Хорошие перспективы', 'Лучше не рассказывать',	'По моим данным - нет',
'Определённо да',	'Знаки говорят - да',	'Сейчас нельзя предсказать',	'Перспективы не очень хорошие',
'Можешь быть уверен в этом',	'Да',	'Сконцентрируйся и спроси опять',	'Весьма сомнительно']
print('Привет, я магический шар! Я знаю ответ на любой твой вопрос')
print('Как вас зовут?')
name = input()
print(f'Привет, {name}!')

def question():
    while True:
        print('Какой у тебя есть вопрос?')
        input()
        print(choice(answers))
        print('Есть ещё вопросы?')
        if input().lower() == 'да':
            question()
        else: print('Тогда прощай! До скорой встречи!')
        break
question()






