import tkinter as tk
from tkinter import messagebox

class WindowManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Login 2025")
        self.geometry("500x600")

        # Container para empilhar as telas
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (LoginWindow, CreateAccountWindow, MainWindow):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginWindow")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise() # Traz a tela para frente

class CreateAccountWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Create an Account", font=("Arial", 18)).pack(pady=20)
        
        tk.Label(self, text="Name:").pack()
        self.name_entry = tk.Entry(self)
        self.name_entry.pack(pady=5)

        tk.Label(self, text="Email:").pack()
        self.email_entry = tk.Entry(self)
        self.email_entry.pack(pady=5)

        tk.Label(self, text="Password:").pack()
        self.pass_entry = tk.Entry(self, show="*")
        self.pass_entry.pack(pady=5)

        tk.Button(self, text="Submit", command=self.submit).pack(pady=20)
        tk.Button(self, text="Already have an Account? Log In", 
                  command=lambda: controller.show_frame("LoginWindow")).pack()

    def submit(self):
        # Aqui iria a lógica de salvar no banco de dados
        messagebox.showinfo("Sucesso", "Conta criada com sucesso!")
        self.controller.show_frame("LoginWindow")

class LoginWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Login", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="Email:").pack()
        self.email_entry = tk.Entry(self)
        self.email_entry.pack(pady=5)

        tk.Label(self, text="Password:").pack()
        self.pass_entry = tk.Entry(self, show="*")
        self.pass_entry.pack(pady=5)

        tk.Button(self, text="Login", command=self.login_btn).pack(pady=20)
        tk.Button(self, text="Não tem uma conta? Bora criar!", 
                  command=lambda: controller.show_frame("CreateAccountWindow")).pack()

    def login_btn(self):
        # Simulação de login
        user = self.email_entry.get()
        if user:
            self.controller.frames["MainWindow"].update_info(user)
            self.controller.show_frame("MainWindow")
        else:
            messagebox.showwarning("Erro", "Digite um email")

class MainWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.lbl_name = tk.Label(self, text="Account Name: ", font=("Arial", 12))
        self.lbl_name.pack(pady=10)

        self.lbl_email = tk.Label(self, text="Email: ", font=("Arial", 12))
        self.lbl_email.pack(pady=10)

        tk.Button(self, text="Sair", command=lambda: controller.show_frame("LoginWindow")).pack(pady=50)

    def update_info(self, email):
        self.lbl_email.config(text=f"Email: {email}")

if __name__ == "__main__":
    app = WindowManager()
    app.mainloop()
