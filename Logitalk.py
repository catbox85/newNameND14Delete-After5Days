from customtkinter import *


class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x300")
        self.title("Logitalk")

        self.menu_frame = CTkFrame(self, width=30,height=300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0,y=0)

        self.is_show_menu = False
        self.speed_anin_menu = -5
        self.btn = CTkButton(self, text='▶️', command=self.toggle_show_menu, width=30)
        self.btn.place(x=0, y=0)

        self.message_entry = CTkEntry(self, placeholder_text="Введіть повідомлення", height=40)
        self.message_entry.place(x=0, y=40)

        self.send_button = CTkButton(self, text = ">", width=50, height=40, command = self.send_message)
        self.send_button.place(x=0, y=50)

        self.chat_field =CTkScrollableFrame(self)
        self.chat_field.place(x=0, y=100)


        self.adaptive_ui()

        ##(Реалізувати за можливості) додати#new
        self.username = 'Misha'
        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(('localhost', 8080))
            hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
            self.sock.send(hello.encode('utf-8'))
            # threading.Thread(target=self.recv_message, daemon=True).start()
        except Exception as e:
            self.add_message(f"Не вдалося підключитися до сервера: {e}")
        # new




    # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
    def toggle_show_menu(self):
        if self.is_show_menu:
            # Якцо меню було відкрите → закриваємо
            self.is_show_menu = False
            self.speed_anin_menu *= -1
            self.btn.configure(text='▶️')
            self.show_menu()
        else:
            self.is_show_menu = True
            self.speed_anin_menu *= -1
            self.btn.configure(text='◀️')
            self.show_menu()

            self.label = CTkLabel(self.menu_frame, text="Ваше ім'я")
            self.label.pack(pady=30)

            self.entry = CTkEntry(self.menu_frame)
            self.entry.pack()

            self.save_button = CTkButton(self.menu_frame, text="Зберегти", command=self.save_name)
            self.save_button.pack()


    # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---
    def show_menu(self):
        self.menu_frame.configure(width=self.menu_frame.winfo_width() + self.speed_anin_menu)
        # Продовжуємо анімацію при відкритті (до 200px)
        if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width() >= 40 and not self.is_show_menu:
            self.after(10, self.show_menu)
            # Видаляємо внутрішні віджети, коли меню згортається
            if self.label:
                self.label.destroy()
            if getattr(self, "entry", None):
                self.entry.destroy()
            if getattr(self, "save_button", None):
                self.save_button.destroy()


    def save_name(self):
        new_name = self.entry.get().strip()
        if new_name:
            self.username = new_name
            self.add_message(f"Ваш новий нік: {self.username}")


    def add_message(self,message,img = None):
            message_frame = CTkFrame(self.chat_field, fg_color='grey')
            message_frame.pack(pady=5, anchor='w')
            wrapleng_size = self.winfo_width() - self.menu_frame.winfo_width() - 40

            if not img:
                CTkLabel(message_frame, text=message, wraplength=wrapleng_size, text_color='white',
                         justify='left').pack(padx=10, pady=5)
            else:
                CTkLabel(message_frame, text=message, wraplength=wrapleng_size, text_color='white', image=img,
                         compound='top', justify='left').pack(padx=10, pady=5)

            

    # --- АДАПТИВНЕ КОМПОНУВАННЯ ---
    def adaptive_ui(self):
        # Висота меню завжди дорівнює висоті вікна
        self.menu_frame.configure(height=self.winfo_height())
        self.chat_field.place(x=self.menu_frame.winfo_width(),y=0)
        self.chat_field.configure(width=self.winfo_width()-self.menu_frame.winfo_width()-20,height=self.winfo_height()-40)

        self.send_button.place(x=self.winfo_width() - 50, y=self.winfo_height() - 40)
        self.message_entry.place(x=self.menu_frame.winfo_width(), y=self.send_button.winfo_y())
        self.message_entry.configure(
            width=self.winfo_width() - self.menu_frame.winfo_width() - self.send_button.winfo_width()
        )


        self.after(50,self.adaptive_ui)

    def send_message(self):
        message = self.message_entry.get()
        if message:
            self.add_message(f"{self.username}: {message}")
            data = f"TEXT@{self.username}@{message}"
            try:
                self.sock.send(data.encode())
            except:
                self.add_message("Нажаль ваші повідомленя не були відправлені")
            self.message_entry.delete(0, 'end')


    def recv_message(self):
        pass

    def handle_line(self, line):
        pass

    def open_image(self):
        pass



# --- ЗАПУСК ---
MainWindow().mainloop()
