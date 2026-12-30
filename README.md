from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (1, 0.85, 0.92, 1)


class GoalMotivator(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        title = Label(
            text="GOAL MOTIVATOR",
            font_size=30,
            color=(0.8, 0, 0.4, 1)
        )

        subtitle = Label(
            text="Dream Big | Work Hard | Become CSP",
            font_size=17,
            color=(0.5, 0, 0.3, 1)
        )

        start = Button(
            text="START MY JOURNEY",
            background_color=(1, 0.2, 0.6, 1),
            font_size=20
        )

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(start)

        return layout


GoalMotivator().run()
