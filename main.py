from PyQt5.QtWidgets import QApplication #импортирование библиотек
from time import*
app = QApplication([])#создавание окна
from random import*#импортирование библиотеки рандом
from main_window import*#импорт "виджетов"
from menu_window import*
class Question(): #создавание класса Question
    def __init__(self, question, answer, wrong_answer1, wrong_answer2, wrong_answer3):#конструктор
        self.question = question
        self.answer = answer
        self.wrong_answer1 = wrong_answer1
        self.wrong_answer2 = wrong_answer2
        self.wrong_answer3 = wrong_answer3
        self.is_active = True
        self.count_ask = 0
        self.count_right = 0
        
    def got_right(self):#функция для правильного ответа
        self.count_ask += 1
        self.count_right += 1
    
    def got_wrong(self):#функция для НЕправильного ответа
        self.count_ask += 1
        
q1 = Question('Яблуко', 'apple', 'apply', 'pineapple', 'application')#наборы вопросов и ответов
q2 = Question('Дім', 'house', 'horse', 'hurry', 'hour')
q3 = Question('Миша', 'mouse', 'mouth', 'muse', 'museum')
q4 = Question('Число', 'number', 'digit', 'amount', 'summary')
questions = [q1, q2, q3, q4]#массив из наборов вопросов и ответов

radio_buttons = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]#список переключаемых кнопок

def new_question():#функция нового вопроса
    global cur_q#возможность ВЕЗДЕ использовать кьюр куестион
    cur_q = choice(questions)#выбор рандомного набора вопросов + ответов
    lb_Question.setText(cur_q.question)
    lb_Corect.setText(cur_q.answer)
    
    shuffle(radio_buttons)#расбрасывание ответов
    radio_buttons[0].setText(cur_q.answer)#выбор правильных и неправильных ответов
    radio_buttons[1].setText(cur_q.wrong_answer1)
    radio_buttons[2].setText(cur_q.wrong_answer2)
    radio_buttons[3].setText(cur_q.wrong_answer3)
    
    RadioGroup.setExclusive(False)#возможность брать несколько объектов
    for button in radio_buttons:
        button.setChecked(False)
    RadioGroup.setExclusive(True)#как в 44 строке, только с 1 объектом

    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Відповісти')#вставление текста "ответить"
def check():#функция проверки ответа
    RadioGroup.setExclusive(False)
    for button in radio_buttons:
        if button.isChecked():
            if button.text() == lb_Corect.text(): #правильный ответ
                cur_q.got_right()
                lb_Result.setText('Вірно!')
            else: #НЕправильный ответ
                cur_q.got_wrong()
                lb_Result.setText('Невірно!')
        break#выход из цикла
    
    RadioGroup.setExclusive(True)#выбор ТОЛЬКО одного
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Наступне питання')#смена текста с "ответить" на "следующий вопрос"
def rest():
    win_card.hide()
    n = box_Minutes.value() * 60
    sleep(n)
    win_card.show()
def click_ok():#проверка кнопки
    if btn_OK.text() == 'Відповісти':
        check()
    else:
        new_question()
btn_Sleep.clicked.connect(rest)
btn_OK.clicked.connect(click_ok)#активация "функции" при нажатии
def menu_generation():
    if cur_q.count_ask == 0:
        c = 0
    else:
        c = (cur_q.count_right / cur_q.count_ask) * 100 
    text = f'Кількість відповідей: {cur_q.count_ask}\n'\
            f'Вірних відповідей: {cur_q.count_right}\n'\
            f'Успішність: {round(c, 2)} %'
    lb_statistic.setText(text)
    menu_win.show()
    win_card.hide()

def clear():
    le_question.clear()
    le_right_ans.clear()
    le_wrong_ans1.clear()
    le_wrong_ans2.clear()
    le_wrong_ans3.clear()
    
btn_clear.clicked.connect(clear)

def add_question():
    new_q = Question(le_question.text(), le_right_ans.text(),
                     le_wrong_ans1.text(), le_wrong_ans2.text(),
                     le_wrong_ans3.text())
    
    questions.append(new_q)
    clear()

btn_add_question.clicked.connect(add_question)
    
def back_menu():
    menu_win.hide()
    win_card.show()


btn_Menu.clicked.connect(menu_generation)
btn_back.clicked.connect(back_menu)
new_question()
app.exec_()
