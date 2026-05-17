import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QTextEdit, QGroupBox, QCheckBox,
                             QPushButton, QLabel, QSpinBox, QRadioButton,
                             QButtonGroup)
from PyQt5.QtCore import Qt


class StringFormatter:
    def __init__(self, separators=None):
        if separators is None:
            self.separators = [' ']
        else:
            self.separators = separators

    def _split_words(self, text):
        words = []
        current_word = ""
        for char in text:
            if char in self.separators:
                if current_word:
                    words.append(current_word)
                    current_word = ""
            else:
                current_word += char
        if current_word:
            words.append(current_word)
        return words

    def _join_words(self, words, original_text=None):
        return ' '.join(words)

    def remove_short_words(self, text, n):
        words = self._split_words(text)
        filtered_words = [word for word in words if len(word) >= n]
        return self._join_words(filtered_words, text)

    def replace_digits_with_star(self, text):
        result = []
        for char in text:
            if char.isdigit():
                result.append('*')
            else:
                result.append(char)
        return ''.join(result)

    def insert_spaces_between_chars(self, text):
        return ' '.join(text)

    def sort_words_by_length(self, text):
        words = self._split_words(text)
        words.sort(key=len)
        return self._join_words(words, text)

    def sort_words_alphabetically(self, text):
        words = self._split_words(text)
        words.sort()
        return self._join_words(words, text)


class StringFormatterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.formatter = StringFormatter()
        self.initUI()

    def initUI(self):
        self.setWindowTitle(" РАЗГОНОВА ЛБ3 ФОРМАТ")
        self.setGeometry(100, 100, 800, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        input_label = QLabel("Исходная строка:")
        main_layout.addWidget(input_label)

        self.input_text = QTextEdit()
        self.input_text.setMaximumHeight(100)
        self.input_text.setPlaceholderText("Введите текст для форматирования...")
        main_layout.addWidget(self.input_text)

        operations_group = QGroupBox("Операции форматирования")
        operations_layout = QVBoxLayout()

        self.check_remove_short = QCheckBox("Удалить слова короче N букв")
        self.check_replace_digits = QCheckBox("Заменить цифры на *")
        self.check_insert_spaces = QCheckBox("Вставить пробелы между символами")
        self.check_sort_length = QCheckBox("Сортировка слов по длине")
        self.check_sort_alpha = QCheckBox("Сортировка слов по алфавиту")

        n_layout = QHBoxLayout()
        n_layout.addWidget(self.check_remove_short)
        n_layout.addWidget(QLabel("N ="))
        self.n_spinbox = QSpinBox()
        self.n_spinbox.setRange(1, 20)
        self.n_spinbox.setValue(3)
        n_layout.addWidget(self.n_spinbox)
        n_layout.addStretch()

        operations_layout.addLayout(n_layout)
        operations_layout.addWidget(self.check_replace_digits)
        operations_layout.addWidget(self.check_insert_spaces)
        operations_layout.addWidget(self.check_sort_length)
        operations_layout.addWidget(self.check_sort_alpha)

        operations_group.setLayout(operations_layout)
        main_layout.addWidget(operations_group)

        order_group = QGroupBox("Порядок выполнения операций")
        order_layout = QHBoxLayout()

        self.order_sequential = QRadioButton("Последовательно (в порядке выбора)")
        self.order_reverse = QRadioButton("В обратном порядке")
        self.order_sequential.setChecked(True)

        order_layout.addWidget(self.order_sequential)
        order_layout.addWidget(self.order_reverse)
        order_layout.addStretch()

        order_group.setLayout(order_layout)
        main_layout.addWidget(order_group)

        buttons_layout = QHBoxLayout()

        self.format_btn = QPushButton("Форматировать")
        self.clear_btn = QPushButton("Очистить")
        self.exit_btn = QPushButton("Выход")

        buttons_layout.addWidget(self.format_btn)
        buttons_layout.addWidget(self.clear_btn)
        buttons_layout.addWidget(self.exit_btn)
        buttons_layout.addStretch()

        main_layout.addLayout(buttons_layout)

        output_label = QLabel("Результат форматирования:")
        main_layout.addWidget(output_label)

        self.output_text = QTextEdit()
        self.output_text.setMaximumHeight(150)
        self.output_text.setReadOnly(True)
        main_layout.addWidget(self.output_text)

        self.format_btn.clicked.connect(self.format_text)
        self.clear_btn.clicked.connect(self.clear_all)
        self.exit_btn.clicked.connect(self.close)

    def format_text(self):
        input_str = self.input_text.toPlainText()

        if not input_str.strip():
            self.output_text.setPlainText("Ошибка: Введите текст для форматирования!")
            return

        operations = []

        if self.check_remove_short.isChecked():
            n = self.n_spinbox.value()
            operations.append(('remove_short', n))

        if self.check_replace_digits.isChecked():
            operations.append(('replace_digits', None))

        if self.check_insert_spaces.isChecked():
            operations.append(('insert_spaces', None))

        if self.check_sort_length.isChecked():
            operations.append(('sort_length', None))

        if self.check_sort_alpha.isChecked():
            operations.append(('sort_alpha', None))

        if not operations:
            self.output_text.setPlainText("Ошибка: Выберите хотя бы одну операцию!")
            return

        if self.order_reverse.isChecked():
            operations.reverse()

        result = input_str

        for op_name, param in operations:
            if op_name == 'remove_short':
                result = self.formatter.remove_short_words(result, param)
            elif op_name == 'replace_digits':
                result = self.formatter.replace_digits_with_star(result)
            elif op_name == 'insert_spaces':
                result = self.formatter.insert_spaces_between_chars(result)
            elif op_name == 'sort_length':
                result = self.formatter.sort_words_by_length(result)
            elif op_name == 'sort_alpha':
                result = self.formatter.sort_words_alphabetically(result)

        output = f"Исходная строка:\n{input_str}\n\n"
        output += "Примененные операции:\n"
        for op_name, param in operations:
            if param:
                output += f"  - Удалить слова короче {param} букв\n"
            else:
                op_names = {
                    'replace_digits': 'Заменить цифры на *',
                    'insert_spaces': 'Вставить пробелы между символами',
                    'sort_length': 'Сортировка по длине',
                    'sort_alpha': 'Сортировка по алфавиту'
                }
                output += f"  - {op_names.get(op_name, op_name)}\n"

        output += f"\nРезультат:\n{result}"
        self.output_text.setPlainText(output)

    def clear_all(self):
        self.input_text.clear()
        self.output_text.clear()
        self.check_remove_short.setChecked(False)
        self.check_replace_digits.setChecked(False)
        self.check_insert_spaces.setChecked(False)
        self.check_sort_length.setChecked(False)
        self.check_sort_alpha.setChecked(False)
        self.n_spinbox.setValue(3)
        self.order_sequential.setChecked(True)


def main():
    app = QApplication(sys.argv)
    window = StringFormatterWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
