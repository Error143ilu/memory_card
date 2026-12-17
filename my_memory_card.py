from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import * #импорт
from random import *

app = QApplication([]) #создание приложения и окна
window = QWidget()
window.resize(400,200)

class Question():
    def __init__(self,q1,ra,wr1,wr2,wr3):
        self.q1 = q1
        self.ra = ra
        self.wr1 = wr1
        self.wr2 = wr2
        self.wr3 = wr3



w1 = QLabel('?') #надпись - вопрос
w2 = QPushButton('Ответить') #кнопка для ответа
group = QGroupBox('Варианты') #группа вариантов ответа
t1 = QRadioButton('1')
t2 = QRadioButton('2')
t3 = QRadioButton('3')
t4 = QRadioButton('4') #варианты
v1 = QVBoxLayout() #1 лайаут(расположение вариантов)
v2 = QVBoxLayout() #2 лайаут(расположение вариантов)
h = QHBoxLayout() #3 лайаут(горизонтальный расположение)

v1.addWidget(t1) 
v1.addWidget(t2)
v2.addWidget(t3)
v2.addWidget(t4) 

h.addLayout(v1)
h.addLayout(v2)

group.setLayout(h)

ansgroup = QGroupBox('Результат')
r1 = QLabel('Правильно/Неправильно')
r2 = QLabel('Ответ:')
rl = QVBoxLayout()
rl.addWidget(r1)
rl.addWidget(r2)
ansgroup.setLayout(rl)
group.hide()
vl = QVBoxLayout()
vl.addWidget(w1)
vl.addWidget(group)
vl.addWidget(ansgroup)
vl.addWidget(w2)
window.setLayout(vl)

bgroup = QButtonGroup()
bgroup.addButton(t1)
bgroup.addButton(t2)
bgroup.addButton(t3)
bgroup.addButton(t4)

def show_result():
    group.hide()
    ansgroup.show()
    w2.setText('Следующий вопрос')

def show_question():
    ansgroup.hide()
    group.show()
    w2.setText('Ответить')
    bgroup.setExclusive(False)
    t1.setChecked(False)
    t2.setChecked(False)
    t3.setChecked(False)
    t4.setChecked(False)
    bgroup.setExclusive(True)

ans = [t1,t2,t3,t4]
def ask(q1 : Question):
    shuffle(ans)
    ans[0].setText(q1.ra)
    ans[1].setText(q1.wr1)
    ans[2].setText(q1.wr2)
    ans[3].setText(q1.wr3)
    w1.setText(q1.q1)
    r2.setText(q1.ra)
    show_question()

ql = list()
ql.append(Question('Когда родился Феликсюняя?', '16 сентября 2000 года', '15 сентября 2001 года', '15 сентября 2000 года', '20 марта 2000 года'))
ql.append(Question('Какой шип канон?', 'Хенликсы', 'Хенлиии', 'ХЁНЛИКСЫ', 'мои лапуси хенлиии'))
ql.append(Question('Какой национальности не существует?','Смурфы','Энцы','Чулымцы','Алеуты'))

def next_question():
    window.total += 1
    cq = randint(0, len(ql) -1)
    ask(ql[cq])

def res(rt):
    r1.setText(rt)
    print('Всего вопросов:', window.total)
    print('Правильных ответов:', window.score)
    print('Рейтинг:', window.score/window.total*100)
    show_result()

def qp():
    if ans[0].isChecked():
        window.score += 1
        res('Правильно')
    else:
        res('Неправильно')

def test():
    if w2.text() == 'Ответить':
        qp()
    else:
        next_question()

w2.clicked.connect(test)

window.total = 0
window.score = 0

next_question()

window.show()
app.exec()




