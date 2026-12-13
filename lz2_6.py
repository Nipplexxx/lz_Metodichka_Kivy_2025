from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class MyApp(App):
    def build(self):
        root = FloatLayout()

        # Заголовок
        root.add_widget(Label(
            text='Float + Grid',
            size_hint=(None, None),
            size=(200, 40),
            pos_hint={'center_x': 0.5, 'top': 1}
        ))

        # Сетка из 4 кнопок
        grid = GridLayout(cols=2, rows=2, size_hint=(0.6, 0.4), pos_hint={'center_x': 0.5, 'center_y': 0.6})
        grid.add_widget(Button(text='Кнопка 1'))
        grid.add_widget(Button(text='Кнопка 2'))
        grid.add_widget(Button(text='Кнопка 3'))
        grid.add_widget(Button(text='Кнопка 4'))
        root.add_widget(grid)

        # Поле ввода внизу
        root.add_widget(TextInput(
            hint_text='Введите текст',
            size_hint=(0.5, None),
            height=40,
            pos_hint={'center_x': 0.5, 'y': 0.1}
        ))

        return root

if __name__ == '__main__':
    MyApp().run()