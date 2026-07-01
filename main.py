import random
import arabic_reshaper
from bidi.algorithm import get_display

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


FONT = "Vazirmatn-Regular.ttf"


def fa(text):
    """تبدیل متن فارسی برای نمایش صحیح در Kivy"""
    return get_display(arabic_reshaper.reshape(text))


class GuessGame(App):

    def build(self):

        self.ramz = random.randint(1, 6)
        self.marhale = 1

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.message = Label(
            text=fa("از ۱ تا ۶ حدس بزن"),
            font_name=FONT,
            font_size=30
        )

        self.input = TextInput(
            multiline=False,
            input_filter="int",
            font_name=FONT,
            font_size=28,
            hint_text=fa("عدد را وارد کن")
        )

        self.button = Button(
            text=fa("حدس بزن"),
            font_name=FONT,
            font_size=28
        )

        self.button.bind(on_press=self.check)

        layout.add_widget(self.message)
        layout.add_widget(self.input)
        layout.add_widget(self.button)

        return layout

    def check(self, instance):

        if self.input.text == "":
            self.message.text = fa("اول یک عدد وارد کن.")
            return

        hads = int(self.input.text)

        # حدس اول
        if self.marhale == 1:

            if hads == self.ramz:
                self.message.text = fa("آفرین، درست حدس زدی.")
                self.button.disabled = True

            else:
                self.message.text = fa("اشتباه گفتی.\nیک بار دیگر بگو.")
                self.marhale = 2
                self.input.text = ""

        # حدس دوم
        else:

            if hads == self.ramz:
                self.message.text = fa("آفرین، درست حدس زدی.")

            else:
                self.message.text = fa(f"اشتباه گفتی.\nعدد درست {self.ramz} بود.")

            self.button.disabled = True


GuessGame().run()