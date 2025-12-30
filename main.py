import tkinter as tk
from tkinter import messagebox
from database import DataBase

class WindowManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Login")
        self.geometry("400x500")

        # Inicializa o Banco de Dados
        self.db = DataBase("users.txt")
        self.current_user_email = ""

        # Container principal
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)

        self.frames = {}
        for F in (LoginWindow, CreateAccountWindow, MainWindow):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginWindow")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        # Se for a tela principal, carrega os dados do usuário logado
        if page_name == "MainWindow":
            frame.on_enter()
        frame.tkraise()

# --- TELA DE LOGIN ---
class LoginWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Login", font=("Arial", 16)).pack(pady=20)
        
        tk.Label(self, text="Email:").pack()
        self.email = tk.Entry(self)
        self.email.pack()

        tk.Label(self, text="Senha:").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Entrar", command=self.loginBtn).pack(pady=10)
        tk.Button(self, text="Criar Conta", command=self.createBtn).pack()

    def loginBtn(self):
        if self.controller.db.validate(self.email.get(), self.password.get()):
            self.controller.current_user_email = self.email.get()
            self.reset()
            self.controller.show_frame("MainWindow")
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos.")

    def createBtn(self):
        self.reset()
        self.controller.show_frame("CreateAccountWindow")

    def reset(self):
        self.email.delete(0, tk.END)
        self.password.delete(0, tk.END)

# --- TELA DE CRIAÇÃO DE CONTA ---
class CreateAccountWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Criar Conta", font=("Arial", 16)).pack(pady=20)

        tk.Label(self, text="Nome:").pack()
        self.namee = tk.Entry(self)
        self.namee.pack()

        tk.Label(self, text="Email:").pack()
        self.email = tk.Entry(self)
        self.email.pack()

        tk.Label(self, text="Senha:").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Enviar", command=self.submit).pack(pady=10)
        tk.Button(self, text="Voltar para Login", command=self.login).pack()

    def submit(self):
        name = self.namee.get()
        email = self.email.get()
        password = self.password.get()

        if name != "" and email != "" and "@" in email and "." in email:
            if password != "":
                self.controller.db.add_user(email, password, name)
                self.reset()
                self.controller.show_frame("LoginWindow")
            else:
                messagebox.showwarning("Formulário Inválido", "Preencha a senha.")
        else:
            messagebox.showwarning("Formulário Inválido", "Preencha todos os campos corretamente.")

    def login(self):
        self.reset()
        self.controller.show_frame("LoginWindow")

    def reset(self):
        self.namee.delete(0, tk.END)
        self.email.delete(0, tk.END)
        self.password.delete(0, tk.END)

# --- TELA PRINCIPAL (PÓS-LOGIN) ---
class MainWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.n = tk.Label(self, text="Nome: ")
        self.n.pack(pady=10)
        self.email_lbl = tk.Label(self, text="Email: ")
        self.email_lbl.pack(pady=10)
        self.created = tk.Label(self, text="Criado em: ")
        self.created.pack(pady=10)

        tk.Button(self, text="Sair", command=self.logOut).pack(pady=20)

    def on_enter(self):
        user_email = self.controller.current_user_email
        password, name, created = self.controller.db.get_user(user_email)
        self.n.config(text="Account Name: " + name)
        self.email_lbl.config(text="Email: " + user_email)
        self.created.config(text="Created On: " + created)

    def logOut(self):
        self.controller.show_frame("LoginWindow")

if __name__ == "__main__":
    app = WindowManager()
    app.mainloop()
