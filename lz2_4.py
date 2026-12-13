from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class MyApp(App):
    def build(self):
        root = GridLayout(cols=2, rows=2, padding=10, spacing=10)

        # Левый верхний угол
        a1 = AnchorLayout(anchor_x='left', anchor_y='top')
        a1.add_widget(Button(text='Левый верх', size_hint=(None, None), size=(150, 50)))
        root.add_widget(a1)

        # Правый верхний угол
        a2 = AnchorLayout(anchor_x='right', anchor_y='top')
        a2.add_widget(Button(text='Правый верх', size_hint=(None, None), size=(150, 50)))
        root.add_widget(a2)

        # Левый нижний угол
        a3 = AnchorLayout(anchor_x='left', anchor_y='bottom')
        a3.add_widget(Label(text='Левый низ', size_hint=(None, None), size=(150, 50)))
        root.add_widget(a3)

        # Правый нижний угол
        a4 = AnchorLayout(anchor_x='right', anchor_y='bottom')
        a4.add_widget(Button(text='Правый низ', size_hint=(None, None), size=(150, 50)))
        root.add_widget(a4)

        return root

if __name__ == '__main__':
    MyApp().run()