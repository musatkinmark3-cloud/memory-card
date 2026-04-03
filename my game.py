import sys
import random

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QRadioButton,
    QVBoxLayout, QHBoxLayout, QGroupBox, QButtonGroup
)


class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


class MemoryCard(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Memory Card")
        self.resize(400, 300)

        self.questions = [
            Question("Столица России?", "Москва", "Париж", "Берлин", "Рим"),
            Question("2 + 2 = ?", "4", "3", "5", "22"),
            Question("Цвет неба в ясный день?", "Синий", "Красный", "Жёлтый", "Чёрный"),
            Question("Сколько дней в неделе?", "7", "5", "6", "8"),
            Question("Какой язык нужен для этого приложения?", "Python", "C++", "Java", "HTML"),
        ]
        self.cur_question = -1
        self.score = 0
        self.total_questions = 0
        self.correct_answers = 0

        self.q_group = QGroupBox("Вопрос")
        self.q_layout = QVBoxLayout()
        self.question_label = QLabel("Текст вопроса")
        self.question_label.setWordWrap(True)
        self.q_layout.addWidget(self.question_label, alignment=Qt.AlignCenter)

        self.rbtn1 = QRadioButton("Ответ 1")
        self.rbtn2 = QRadioButton("Ответ 2")
        self.rbtn3 = QRadioButton("Ответ 3")
        self.rbtn4 = QRadioButton("Ответ 4")

        self.answers_group = QButtonGroup(self)
        self.answers_group.addButton(self.rbtn1)
        self.answers_group.addButton(self.rbtn2)
        self.answers_group.addButton(self.rbtn3)
        self.answers_group.addButton(self.rbtn4)

        self.answers_layout = QVBoxLayout()
        self.answers_layout.addWidget(self.rbtn1)
        self.answers_layout.addWidget(self.rbtn2)
        self.answers_layout.addWidget(self.rbtn3)
        self.answers_layout.addWidget(self.rbtn4)

        self.answers_box = QGroupBox("Варианты ответов")
        self.answers_box.setLayout(self.answers_layout)

        self.q_layout.addWidget(self.answers_box)
        self.q_group.setLayout(self.q_layout)

        self.result_group = QGroupBox("Результат")
        self.result_layout = QVBoxLayout()
        self.result_label = QLabel("Правильно")
        self.answer_label = QLabel("Правильный ответ")
        self.result_layout.addWidget(self.result_label, alignment=Qt.AlignCenter)
        self.result_layout.addWidget(self.answer_label, alignment=Qt.AlignCenter)
        self.result_group.setLayout(self.result_layout)
        self.result_group.hide()

        self.btn_ok = QPushButton("Ответить")
        self.btn_ok.clicked.connect(self.start_test)

        self.stat_label = QLabel("")
        self.stat_label.setAlignment(Qt.AlignCenter)

        self.main_layout = QVBoxLayout()
        self.main_layout.addWidget(self.q_group)
        self.main_layout.addWidget(self.result_group)
        self.main_layout.addSpacing(10)
        self.main_layout.addWidget(self.btn_ok, alignment=Qt.AlignCenter)
        self.main_layout.addWidget(self.stat_label)
        self.setLayout(self.main_layout)

        self.ask(random.choice(self.questions))

    def ask(self, question):
        self.question_label.setText(question.question)
        answers = [question.right_answer, question.wrong1, question.wrong2, question.wrong3]
        random.shuffle(answers)
        self.rbtn1.setText(answers[0])
        self.rbtn2.setText(answers[1])
        self.rbtn3.setText(answers[2])
        self.rbtn4.setText(answers[3])

        self.right_answer = question.right_answer
        self.show_question()
        self.total_questions += 1
        self.print_stats()

    def show_result(self):
        self.q_group.hide()
        self.result_group.show()
        self.answer_label.setText(f"Правильный ответ: {self.right_answer}")
        self.btn_ok.setText("Следующий вопрос")

        if self.get_checked_answer() == self.right_answer:
            self.result_label.setText("Правильно")
            self.score += 1
            self.correct_answers += 1
        else:
            self.result_label.setText("Неправильно")

        self.print_stats()

    def show_question(self):
        self.result_group.hide()
        self.q_group.show()
        self.btn_ok.setText("Ответить")
        for rb in [self.rbtn1, self.rbtn2, self.rbtn3, self.rbtn4]:
            rb.setChecked(False)

    def start_test(self):
        if self.btn_ok.text() == "Ответить":
            self.show_result()
        else:
            self.next_question()

    def next_question(self):
        self.cur_question = random.randint(0, len(self.questions) - 1)
        self.ask(self.questions[self.cur_question])

    def get_checked_answer(self):
        for rb in [self.rbtn1, self.rbtn2, self.rbtn3, self.rbtn4]:
            if rb.isChecked():
                return rb.text()
        return ""

    def print_stats(self):
        rating = 0
        if self.total_questions > 0:
            rating = (self.correct_answers / self.total_questions) * 100
        self.stat_label.setText(
            f"Верных ответов: {self.correct_answers} | "
            f"Всего вопросов: {self.total_questions} | "
            f"Рейтинг: {rating:.0f}%"
        )


app = QApplication(sys.argv)
window = MemoryCard()
window.show()
sys.exit(app.exec_())