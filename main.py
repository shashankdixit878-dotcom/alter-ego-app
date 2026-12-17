
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.animation import Animation
from kivy.clock import Clock

Window.clearcolor = (0.035, 0.035, 0.05, 1)


class AlterEgoApp(App):

    def build(self):
        self.sm = ScreenManager(
            transition=FadeTransition(duration=0.4)
        )

        self.sm.add_widget(self.home_screen())
        self.sm.add_widget(self.summon_screen())

        return self.sm

    def home_screen(self):
        screen = Screen(name="home")

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        title = Label(
            text="ALTER EGO",
            font_size=sp(32),
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(65)
        )
        layout.add_widget(title)

        subtitle = Label(
            text="CHOOSE YOUR ALTER EGO",
            font_size=sp(14),
            color=(0.7, 0.7, 0.75, 1),
            size_hint_y=None,
            height=dp(35)
        )
        layout.add_widget(subtitle)

        characters = [
            ("STUDY", "Peter Parker"),
            ("PHYSIQUE", "Superman"),
            ("MINDSET", "Batman"),
            ("SELF-CONTROL", "Superman"),
            ("SKILLS", "Cyborg")
        ]

        for domain, character in characters:
            btn = Button(
                text=f"{domain}\n{character}",
                font_size=sp(17),
                bold=True,
                size_hint_y=None,
                height=dp(75),
                background_normal="",
                background_color=(0.13, 0.13, 0.19, 1),
                color=(1, 1, 1, 1)
            )

            btn.bind(
                on_release=lambda instance, d=domain, c=character:
                self.summon(d, c)
            )

            layout.add_widget(btn)

        screen.add_widget(layout)
        return screen

    def summon_screen(self):
        screen = Screen(name="summon")

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(20)
        )

        layout.add_widget(Label(
            text="ALTER EGO SUMMONED",
            font_size=sp(17),
            color=(0.85, 0.15, 0.2, 1),
            size_hint_y=None,
            height=dp(55)
        ))

        self.character_label = Label(
            text="",
            font_size=sp(26),
            bold=True,
            color=(1, 1, 1, 1),
            opacity=0
        )
        layout.add_widget(self.character_label)

        self.domain_label = Label(
            text="",
            font_size=sp(17),
            color=(0.75, 0.75, 0.8, 1)
        )
        layout.add_widget(self.domain_label)

        back = Button(
            text="BACK TO HOME",
            size_hint_y=None,
            height=dp(55),
            background_normal="",
            background_color=(0.65, 0.08, 0.13, 1)
        )

        back.bind(
            on_release=lambda instance:
            setattr(self.sm, "current", "home")
        )

        layout.add_widget(back)
        screen.add_widget(layout)

        return screen

    def summon(self, domain, character):
        self.character_label.text = character.upper()
        self.domain_label.text = "DOMAIN: " + domain

        self.character_label.opacity = 0
        self.character_label.font_size = sp(26)

        self.sm.current = "summon"

        Clock.schedule_once(
            lambda dt: Animation(
                opacity=1,
                font_size=sp(40),
                duration=1.0
            ).start(self.character_label),
            0.2
        )


if __name__ == "__main__":
    AlterEgoApp().run()
