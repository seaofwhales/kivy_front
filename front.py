from kivymd.app import MDApp
from kivymd.uix.pickers import MDDatePicker
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from datetime import date

class ReminderApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "BlueGray"
        self.selected_date = None

        # Виджеты интерфейса
        self.date_label = MDLabel(text="Выберите дату", halign="center", font_style="H5")
        self.reminder_input = MDTextField(hint_text="Введите напоминание", size_hint_x=0.8, pos_hint={"center_x": 0.5})
        self.save_button = MDRaisedButton(text="Сохранить", pos_hint={"center_x": 0.5})
        self.save_button.bind(on_release=self.save_reminder)

        layout = MDBoxLayout(orientation="vertical", spacing=20, padding=40)
        layout.add_widget(self.date_label)
        layout.add_widget(self.reminder_input)
        layout.add_widget(self.save_button)

        # Кнопка для выбора даты
        self.date_picker_button = MDRaisedButton(text="Открыть календарь", pos_hint={"center_x": 0.5})
        self.date_picker_button.bind(on_release=self.show_date_picker)
        layout.add_widget(self.date_picker_button)

        return layout

    def show_date_picker(self, instance):
        date_dialog = MDDatePicker()
        date_dialog.bind(on_save=self.on_date_selected, on_cancel=self.on_cancel)
        date_dialog.open()

    def on_date_selected(self, instance, value, date_range):
        self.selected_date = value
        self.date_label.text = f"Выбранная дата: {value.strftime('%d.%m.%Y')}"

    def on_cancel(self, instance, value):
        self.date_label.text = "Выбор даты отменён"

    def save_reminder(self, instance):
        if self.selected_date and self.reminder_input.text:
            reminder_text = self.reminder_input.text
            date_str = self.selected_date.strftime('%d.%m.%Y')
            dialog = MDDialog(
                title="Напоминание сохранено",
                text=f"Дата: {date_str}\nТекст: {reminder_text}",
                buttons=[MDRaisedButton(text="OK", on_release=lambda x: dialog.dismiss())]
            )
            dialog.open()

ReminderApp().run()
