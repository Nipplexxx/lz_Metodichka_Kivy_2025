from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.animation import Animation
import random

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.label = Label(text='Главный экран', font_size=30)
        layout.add_widget(self.label)
        layout.add_widget(Button(text='Задание 2: Мигающий текст', on_press=self.go_blink))
        layout.add_widget(Button(text='Задание 4: Случайный размер', on_press=self.go_size))
        layout.add_widget(Button(text='Задание 6: Последовательные анимации', on_press=self.go_seq))
        self.add_widget(layout)

    def on_enter(self):
        # Медленно мигающий текст
        anim = Animation(opacity=0.2, duration=1) + Animation(opacity=1, duration=1)
        anim.repeat = True
        anim.start(self.label)

    def go_blink(self, instance):
        self.manager.current = 'blink'

    def go_size(self, instance):
        self.manager.current = 'size'

    def go_seq(self, instance):
        self.manager.current = 'seq'

class BlinkScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.label = Label(text='Медленно мигающий текст', font_size=28)
        layout.add_widget(self.label)
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def on_enter(self):
        anim = Animation(opacity=0.1, duration=1.5) + Animation(opacity=1, duration=1.5)
        anim.repeat = True
        anim.start(self.label)

    def go_back(self, instance):
        self.manager.current = 'main'

class SizeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        layout.add_widget(Label(text='Кнопки меняют размер', font_size=24))
        self.btn1 = Button(text='Кнопка 1', size_hint=(None, None), size=(150, 50))
        self.btn2 = Button(text='Кнопка 2', size_hint=(None, None), size=(150, 50))
        layout.add_widget(self.btn1)
        layout.add_widget(self.btn2)
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def on_enter(self):
        # Случайный размер при входе на экран
        size1 = random.randint(120, 250)
        size2 = random.randint(120, 250)
        Animation(size=(size1, 60), duration=0.8).start(self.btn1)
        Animation(size=(size2, 60), duration=0.8).start(self.btn2)

    def go_back(self, instance):
        self.manager.current = 'main'

class SeqScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.label = Label(text='Последовательные анимации', font_size=26)
        self.btn = Button(text='Анимированная кнопка', size_hint=(None, None), size=(200, 50))
        layout.add_widget(self.label)
        layout.add_widget(self.btn)
        layout.add_widget(Button(text='Назад', on_press=self.go_back))
        self.add_widget(layout)

    def on_enter(self):
        # Три последовательные анимации на каждом виджете
        anim_label = (Animation(font_size=40, duration=0.8) +
                      Animation(opacity=0.3, duration=0.6) +
                      Animation(opacity=1, font_size=26, duration=0.8))
        anim_label.start(self.label)

        anim_btn = (Animation(size=(280, 70), duration=0.7) +
                    Animation(pos_hint={'center_x': 0.3}, duration=0.6) +
                    Animation(size=(200, 50), duration=0.7))
        anim_btn.start(self.btn)

    def go_back(self, instance):
        self.manager.current = 'main'

class MyApp(App):
    def build(self):
        sm = ScreenManager(transition=SlideTransition(duration=0.4))
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(BlinkScreen(name='blink'))
        sm.add_widget(SizeScreen(name='size'))
        sm.add_widget(SeqScreen(name='seq'))
        return sm

if __name__ == '__main__':
    MyApp().run()