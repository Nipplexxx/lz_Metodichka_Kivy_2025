from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
import webbrowser

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        layout.add_widget(Label(text='Переход по ссылкам', font_size=20))

        self.pole = TextInput(hint_text='Введите ссылку', size_hint_y=None, height=40)
        layout.add_widget(self.pole)

        btn1 = Button(text='Открыть ссылку', size_hint_y=None, height=40)
        btn1.bind(on_press=self.otkrit)
        layout.add_widget(btn1)

        btn2 = Button(text='Google', size_hint_y=None, height=40)
        btn2.bind(on_press=lambda x: webbrowser.open('https://google.com'))
        layout.add_widget(btn2)

        btn3 = Button(text='YouTube', size_hint_y=None, height=40)
        btn3.bind(on_press=lambda x: webbrowser.open('https://youtube.com'))
        layout.add_widget(btn3)

        btn4 = Button(text='Python', size_hint_y=None, height=40)
        btn4.bind(on_press=lambda x: webbrowser.open('https://python.org'))
        layout.add_widget(btn4)

        return layout

    def otkrit(self, instance):
        ssilka = self.pole.text
        if ssilka:
            if not ssilka.startswith('http'):
                ssilka = 'https://' + ssilka
            webbrowser.open(ssilka)
        else:
            print('Ссылка не введена')

if __name__ == '__main__':
    MyApp().run()