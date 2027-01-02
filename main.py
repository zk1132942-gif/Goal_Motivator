
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp, sp
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
import random


class GoalMotivatorApp(App):

    def build(self):

        self.title = "Goal Motivator"

        self.messages = [
            "Never give up on your dreams!\n\nApne khwabon ko kabhi mat chhorain.",
            "Work hard today for a better tomorrow!\n\nAaj mehnat karein, kal kamyabi milegi.",
            "Believe in yourself!\n\nKhud par yaqeen rakhein.",
            "Every small step takes you closer to success!\n\nHar chhota qadam kamyabi ke qareeb lata hai.",
            "Your future depends on what you do today!\n\nAap ka mustaqbil aaj ki mehnat se banta hai."
        ]

        root = BoxLayout(
            orientation="vertical",
            padding=dp(24),
            spacing=dp(18)
        )

        with root.canvas.before:
            Color(0.06, 0.09, 0.18, 1)
            self.bg = RoundedRectangle(
                pos=root.pos,
                size=root.size,
                radius=[0]
            )

        root.bind(
            pos=self.update_bg,
            size=self.update_bg
        )

        title = Label(
            text="GOAL MOTIVATOR",
            font_size=sp(27),
            bold=True,
            color=(0.35, 0.85, 1, 1),
            size_hint_y=None,
            height=dp(65)
        )

        subtitle = Label(
            text="Your Dreams. Your Goals. Your Success.",
            font_size=sp(15),
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(45)
        )

        heading = Label(
            text="Daily Motivation",
            font_size=sp(22),
            bold=True,
            color=(1, 0.8, 0.3, 1),
            size_hint_y=None,
            height=dp(55)
        )

        self.message_label = Label(
            text=random.choice(self.messages),
            font_size=sp(19),
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle"
        )

        self.message_label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )

        motivation_button = Button(
            text="NEW MOTIVATION",
            font_size=sp(17),
            bold=True,
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.1, 0.45, 0.85, 1),
            size_hint_y=None,
            height=dp(58)
        )

        motivation_button.bind(
            on_press=self.change_message
        )

        footer = Label(
            text="Stay Focused | Keep Working | Never Give Up",
            font_size=sp(12),
            color=(0.7, 0.8, 0.9, 1),
            size_hint_y=None,
            height=dp(45)
        )

        root.add_widget(title)
        root.add_widget(subtitle)
        root.add_widget(heading)
        root.add_widget(self.message_label)
        root.add_widget(motivation_button)
        root.add_widget(footer)

        return root

    def update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size

    def change_message(self, instance):
        self.message_label.text = random.choice(
            self.messages
        )


if __name__ == "__main__":
    GoalMotivatorApp().run()
    
