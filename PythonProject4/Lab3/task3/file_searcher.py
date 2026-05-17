import sys
import os
import datetime
import re
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QTableWidget, QTableWidgetItem,
                             QMenuBar, QMenu, QAction, QFileDialog, QMessageBox,
                             QStatusBar, QHeaderView, QLabel)
from PyQt5.QtCore import Qt


class FileSearcher(QMainWindow):
    def __init__(self):
        super().__init__()
        self.search_results = []
        self.current_file = None
        self.log_file = Path("script18.log")

        self.init_ui()
        self.check_log_file()

    def init_ui(self):
        self.setWindowTitle("РАЗГОНОВА ЛБ3 ФАЙЛ")
        self.setGeometry(100, 100, 900, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Найденная строка", "Позиция", "Дата и время поиска"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table)

        self.create_menu()
        self.create_status_bar()

    def create_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Файл")

        open_action = QAction("Открыть...", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        log_menu = menubar.addMenu("Лог")

        export_action = QAction("Экспорт...", self)
        export_action.triggered.connect(self.export_log)
        log_menu.addAction(export_action)

        add_action = QAction("Добавить в лог", self)
        add_action.triggered.connect(self.add_to_log)
        log_menu.addAction(add_action)

        view_action = QAction("Просмотр", self)
        view_action.triggered.connect(self.view_log)
        log_menu.addAction(view_action)

    def create_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        self.status_label = QLabel("Готов к работе")
        self.size_label = QLabel("")

        self.status_bar.addWidget(self.status_label, 6)
        self.status_bar.addWidget(self.size_label, 4)

    def check_log_file(self):
        if not self.log_file.exists():
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Information)
            msg.setWindowTitle("Информация")
            msg.setText("Файл лога не найден. Файл будет создан автоматически")
            msg.setStandardButtons(QMessageBox.Ok)
            msg.exec_()

            self.log_file.touch()

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть файл",
            "",
            "Текстовые файлы (*.txt);;Все файлы (*.*)"
        )

        if file_path:
            self.search_in_file(file_path)

    def search_in_file(self, file_path):
        try:
            file_size = os.path.getsize(file_path)
            formatted_size = self.format_file_size(file_size)

            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()

                pattern = r'[^.!?]+[.!?]'
                matches = re.findall(pattern, content)

                current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                for match in matches:
                    match = match.strip()
                    if match:
                        position = content.find(match)
                        self.add_result_to_table(match, str(position), current_time)
                        self.search_results.append((match, position, current_time))

                self.status_label.setText(f"Обработан файл {file_path}")
                self.size_label.setText(formatted_size)

                QMessageBox.information(self, "Успех", f"Найдено {len(matches)} строк")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обработать файл:\n{str(e)}")

    def add_result_to_table(self, string, position, time):
        row = self.table.rowCount()
        self.table.insertRow(row)

        self.table.setItem(row, 0, QTableWidgetItem(string))
        self.table.setItem(row, 1, QTableWidgetItem(position))
        self.table.setItem(row, 2, QTableWidgetItem(time))

        self.table.resizeRowToContents(row)

    def format_file_size(self, size):
        formatted = f"{size:,}".replace(",", " ")

        if size % 10 == 1 and size % 100 != 11:
            word = "байт"
        elif 2 <= size % 10 <= 4 and (size % 100 < 10 or size % 100 >= 20):
            word = "байта"
        else:
            word = "байт"

        return f"{formatted} {word}"

    def export_log(self):
        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "Предупреждение", "Нет данных для экспорта")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить файл",
            "",
            "Текстовые файлы (*.txt);;Все файлы (*.*)"
        )

        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    for result in self.search_results:
                        f.write(f"{result[0]} | {result[1]} | {result[2]}\n")
                QMessageBox.information(self, "Успех", "Экспорт выполнен успешно")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

    def add_to_log(self):
        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "Предупреждение", "Нет данных для добавления в лог")
            return

        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(f"\n--- Поиск выполнен: {datetime.datetime.now()} ---\n")
                for result in self.search_results:
                    f.write(f"{result[0]} | {result[1]} | {result[2]}\n")
            QMessageBox.information(self, "Успех", "Данные добавлены в файл лога")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить в лог:\n{str(e)}")

    def view_log(self):
        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы действительно хотите открыть лог? Данные последних поисков будут потеряны!",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                if self.log_file.exists():
                    self.table.setRowCount(0)
                    self.search_results = []

                    with open(self.log_file, 'r', encoding='utf-8') as f:
                        lines = f.readlines()

                    for line in lines:
                        line = line.strip()
                        if line and not line.startswith("---"):
                            parts = line.split(' | ')
                            if len(parts) == 3:
                                self.add_result_to_table(parts[0], parts[1], parts[2])
                                self.search_results.append(tuple(parts))

                    self.status_label.setText("Открыт лог")
                    self.size_label.setText("")
                    QMessageBox.information(self, "Успех", f"Загружено {self.table.rowCount()} записей из лога")
                else:
                    QMessageBox.warning(self, "Ошибка", "Файл лога не найден")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать лог:\n{str(e)}")


def main():
    app = QApplication(sys.argv)
    window = FileSearcher()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()