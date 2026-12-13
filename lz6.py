import json
import requests
import sqlite3
import xml.etree.ElementTree as ET
import threading
import time
from datetime import datetime
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.dropdown import DropDown
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.properties import ObjectProperty

class Database:
    def __init__(self):
        self.conn = sqlite3.connect('lab6.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS currencies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT, name TEXT, value REAL, date TEXT
            )
        ''')
        self.conn.commit()

    def save(self, code, name, value):
        self.cursor.execute(
            "INSERT INTO currencies (code, name, value, date) VALUES (?, ?, ?, ?)",
            (code, name, value, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        self.conn.commit()

db = Database()

class MyDropDown(DropDown):
    pass

class FirstScreen(Screen):
    drop = ObjectProperty(None)
    open_btn = ObjectProperty(None)
    next_btn = ObjectProperty(None)
    path_input = ObjectProperty(None)

    def on_start_app(self, keys):
        self.drop = MyDropDown()
        for code, info in keys.items():
            btn = Button(text=f"{info['Name']} ({code})", size_hint_y=None, height=44)
            btn.bind(on_release=lambda b, c=code: self.drop.select(c))
            self.drop.add_widget(btn)
        self.open_btn.bind(on_release=self.drop.open)
        self.drop.bind(on_select=self.on_select)

    def on_select(self, instance, code):
        self.open_btn.text = code
        self.selected_code = code
        self.next_btn.disabled = False

    def show_popup(self):
        data = requests.get("https://www.cbr-xml-daily.ru/daily_json.js").json()
        val = data["Valute"][self.selected_code]
        info = f"{val['Name']}\nКурс: {val['Value']} руб.\nНоминал: {val['Nominal']}"
        db.save(self.selected_code, val['Name'], val['Value'])
        Popup(title=self.selected_code, content=Label(text=info), size_hint=(0.7, 0.4)).open()

    def save_json(self):
        path = self.path_input.text.strip() or "currencies.json"
        data = requests.get("https://www.cbr-xml-daily.ru/daily_json.js").json()["Valute"]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        Popup(title="Готово", content=Label(text=f"Сохранено в {path}"), size_hint=(0.6, 0.3)).open()

    def save_xml(self):
        path = self.path_input.text.strip() or "currencies.xml"
        data = requests.get("https://www.cbr-xml-daily.ru/daily_json.js").json()["Valute"]
        root = ET.Element("Currencies")
        for code, info in list(data.items())[:15]:
            cur = ET.SubElement(root, "Currency", code=code)
            ET.SubElement(cur, "Name").text = info["Name"]
            ET.SubElement(cur, "Value").text = str(info["Value"])
        ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
        Popup(title="Готово", content=Label(text=f"Сохранено в {path}"), size_hint=(0.6, 0.3)).open()

    def go_async(self):
        self.manager.current = "async_screen"

class AsyncScreen(Screen):
    col1 = ObjectProperty(None)
    col2 = ObjectProperty(None)
    col3 = ObjectProperty(None)

    def start_tasks(self):
        threading.Thread(target=self.task_requests, daemon=True).start()

    def task_requests(self):
        urls = [
            "https://www.cbr-xml-daily.ru/daily_json.js",
            "https://www.cbr-xml-daily.ru/daily_json.js",
            "https://www.cbr-xml-daily.ru/daily_json.js"
        ]
        for i, url in enumerate(urls):
            try:
                data = requests.get(url, timeout=10).json()
                text = f"USD: {data['Valute']['USD']['Value']}"
            except:
                text = "Ошибка"
            time.sleep(5)
            if i == 0:
                self.col1.text = text
            elif i == 1:
                self.col2.text = text
            elif i == 2:
                self.col3.text = text

    def go_back(self):
        self.manager.current = "first_screen"

class MyApp(App):
    def build(self):
        Builder.load_file('lab6.kv')
        self.sm = ScreenManager()
        self.first = FirstScreen(name="first_screen")
        self.async_screen = AsyncScreen(name="async_screen")
        self.sm.add_widget(self.first)
        self.sm.add_widget(self.async_screen)
        return self.sm

    def on_start(self):
        data = requests.get("https://www.cbr-xml-daily.ru/daily_json.js").json()
        self.first.on_start_app(data["Valute"])

if __name__ == "__main__":
    MyApp().run()