from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect('lab4.db')
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT,
                group_name TEXT
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS grades (
                id INTEGER PRIMARY KEY,
                student_id INTEGER,
                subject TEXT,
                grade INTEGER
            )
        ''')
        self.conn.commit()

    def insert_sample_data(self):
        self.cursor.execute("INSERT OR IGNORE INTO students VALUES (1, 'Иванов', 'ИСТ-231')")
        self.cursor.execute("INSERT OR IGNORE INTO students VALUES (2, 'Петров', 'ИСТ-231')")
        self.cursor.execute("INSERT OR IGNORE INTO grades VALUES (1, 1, 'Python', 5)")
        self.cursor.execute("INSERT OR IGNORE INTO grades VALUES (2, 1, 'Kivy', 4)")
        self.cursor.execute("INSERT OR IGNORE INTO grades VALUES (3, 2, 'Python', 3)")
        self.conn.commit()

db = Database()
db.insert_sample_data()

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text='Лабораторная 4', font_size=24))
        layout.add_widget(Button(text='Задание 2: JOIN', on_press=self.go_join))
        layout.add_widget(Button(text='Задание 4: Сбор данных', on_press=self.go_collect))
        layout.add_widget(Button(text='Задание 6: WHERE', on_press=self.go_where))
        self.add_widget(layout)

    def go_join(self, instance):
        self.manager.current = 'join'

    def go_collect(self, instance):
        self.manager.current = 'collect'

    def go_where(self, instance):
        self.manager.current = 'where'

class JoinScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text='SELECT JOIN (студенты + оценки)'))
        self.result = Label(text='')
        layout.add_widget(self.result)
        layout.add_widget(Button(text='Выполнить JOIN', on_press=self.do_join))
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def do_join(self, instance):
        db.cursor.execute('''
            SELECT students.name, students.group_name, grades.subject, grades.grade
            FROM students
            JOIN grades ON students.id = grades.student_id
        ''')
        rows = db.cursor.fetchall()
        text = '\n'.join([f"{r[0]} | {r[1]} | {r[2]} | {r[3]}" for r in rows])
        self.result.text = text if text else 'Нет данных'

    def go_back(self, instance):
        self.manager.current = 'main'

class CollectScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text='Сбор данных в отдельные таблицы'))
        self.result = Label(text='')
        layout.add_widget(self.result)
        layout.add_widget(Button(text='Собрать данные', on_press=self.do_collect))
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def do_collect(self, instance):
        # Создаём отдельную таблицу с результатами
        db.cursor.execute('DROP TABLE IF EXISTS result_table')
        db.cursor.execute('''
            CREATE TABLE result_table AS
            SELECT students.name, grades.subject, grades.grade
            FROM students
            JOIN grades ON students.id = grades.student_id
        ''')
        db.conn.commit()
        db.cursor.execute('SELECT * FROM result_table')
        rows = db.cursor.fetchall()
        text = '\n'.join([str(r) for r in rows])
        self.result.text = 'Таблица result_table создана:\n' + text

    def go_back(self, instance):
        self.manager.current = 'main'

class WhereScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text='Выборка с WHERE'))
        self.input = TextInput(hint_text='Введите оценку (например 5)', multiline=False)
        layout.add_widget(self.input)
        self.result = Label(text='')
        layout.add_widget(self.result)
        layout.add_widget(Button(text='Найти', on_press=self.do_where))
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def do_where(self, instance):
        try:
            grade = int(self.input.text)
            db.cursor.execute('''
                SELECT students.name, grades.subject, grades.grade
                FROM students
                JOIN grades ON students.id = grades.student_id
                WHERE grades.grade = ?
            ''', (grade,))
            rows = db.cursor.fetchall()
            text = '\n'.join([str(r) for r in rows])
            self.result.text = text if text else 'Ничего не найдено'
        except:
            self.result.text = 'Введите число'

    def go_back(self, instance):
        self.manager.current = 'main'

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(JoinScreen(name='join'))
        sm.add_widget(CollectScreen(name='collect'))
        sm.add_widget(WhereScreen(name='where'))
        return sm

if __name__ == '__main__':
    MyApp().run()