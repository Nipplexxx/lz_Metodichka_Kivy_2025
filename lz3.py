from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle
from kivy.properties import StringProperty, ListProperty, NumericProperty
import math

class Risovalka(Widget):
    mode = StringProperty('line')
    color = ListProperty([0, 0, 1, 1])
    tolshina = NumericProperty(5)

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return
        with self.canvas:
            Color(*self.color)
            if self.mode == 'line':
                touch.ud['line'] = Line(points=(touch.x, touch.y), width=self.tolshina)
            elif self.mode == 'rect':
                touch.ud['x'] = touch.x
                touch.ud['y'] = touch.y
                touch.ud['rect'] = Rectangle(pos=(touch.x, touch.y), size=(1, 1))
            elif self.mode == 'star':
                points = []
                cx, cy = touch.x, touch.y
                r = 40
                for i in range(5):
                    angle = math.radians(i * 144 - 90)
                    points += [cx + r * math.cos(angle), cy + r * math.sin(angle)]
                Line(points=points + points[:2], width=3, close=True)

    def on_touch_move(self, touch):
        if not self.collide_point(*touch.pos):
            return
        if self.mode == 'line' and 'line' in touch.ud:
            touch.ud['line'].points += [touch.x, touch.y]
        elif self.mode == 'rect' and 'rect' in touch.ud:
            touch.ud['rect'].size = (touch.x - touch.ud['x'], touch.y - touch.ud['y'])

class RootLayout(BoxLayout):
    pass

class MyApp(App):
    def build(self):
        return RootLayout()

if __name__ == '__main__':
    MyApp().run()