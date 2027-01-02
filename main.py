import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

# Mobile screen ke mutabiq dark background color
Window.clearcolor = (0.12, 0.14, 0.18, 1)

QUOTES = [
    "Har bara maqsad ek chote qadam se shuru hota hai!",
    "Aaj ki mehnat kal ki kamyabi hai. Lage raho!",
    "Rukna mana hai, chahe raftar ahista hi kyun na ho.",
    "Tum kar sakte ho! Bas apne goal par focus rakho.",
    "Kamyabi unhi ko milti hai jo haar nahi maante."
]


class GoalMotivatorApp(App):
    def build(self):
        self.title = "Goal Motivator"

        # Main vertical layout
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # Header Title
        header = Label(
            text="Goal Motivator",
            font_size='28sp',
            bold=True,
            color=(0.2, 0.8, 0.6, 1),
            size_hint_y=None,
            height=60
        )
        main_layout.add_widget(header)

        # Motivational Quote Box
        self.quote_label = Label(
            text=random.choice(QUOTES),
            font_size='16sp',
            italic=True,
            color=(0.9, 0.9, 0.9, 1),
            halign='center',
            valign='middle',
            size_hint_y=None,
            height=80
        )
        self.quote_label.bind(size=self.quote_label.setter('text_size'))
        main_layout.add_widget(self.quote_label)

        # New Quote Button
        quote_btn = Button(
            text="Naya Motivational Quote",
            font_size='16sp',
            background_color=(0.2, 0.6, 0.86, 1),
            background_normal='',
            size_hint_y=None,
            height=50
        )
        quote_btn.bind(on_press=self.change_quote)
        main_layout.add_widget(quote_btn)

        # Input Section (Goal likhne ke liye)
        input_layout = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=55)

        self.goal_input = TextInput(
            hint_text="Apna naya goal likhein...",
            multiline=False,
            font_size='16sp',
            padding=[15, 15, 15, 15]
        )
        input_layout.add_widget(self.goal_input)

        add_btn = Button(
            text="Add",
            font_size='16sp',
            bold=True,
            background_color=(0.18, 0.8, 0.44, 1),
            background_normal='',
            size_hint_x=None,
            width=100
        )
        add_btn.bind(on_press=self.add_goal)
        input_layout.add_widget(add_btn)

        main_layout.add_widget(input_layout)

        # Goals List (Scrollable)
        scroll = ScrollView()
        self.goals_list = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        self.goals_list.bind(minimum_height=self.goals_list.setter('height'))
        scroll.add_widget(self.goals_list)

        main_layout.add_widget(scroll)

        return main_layout

    def change_quote(self, instance):
        self.quote_label.text = random.choice(QUOTES)

    def add_goal(self, instance):
        goal_text = self.goal_input.text.strip()
        if not goal_text:
            return

        # Har goal ke liye ek row
        goal_row = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=55)

        goal_label = Label(
            text=f"• {goal_text}",
            font_size='17sp',
            color=(1, 1, 1, 1),
            halign='left',
            valign='middle'
        )
        goal_label.bind(size=goal_label.setter('text_size'))
        goal_row.add_widget(goal_label)

        done_btn = Button(
            text="Done",
            font_size='14sp',
            background_color=(0.9, 0.3, 0.24, 1),
            background_normal='',
            size_hint_x=None,
            width=90
        )
        done_btn.bind(on_press=lambda btn: self.goals_list.remove_widget(goal_row))
        goal_row.add_widget(done_btn)

        self.goals_list.add_widget(goal_row)
        self.goal_input.text = ""


if __name__ == '__main__':
    GoalMotivatorApp().run()
    
