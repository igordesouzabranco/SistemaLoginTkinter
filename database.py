import datetime

class DataBase:
    def __init__(self, filename):
        self.filename = filename
        self.users = {}
        self.load()

    def load(self):
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    # O strip() remove espaços e o split(";") divide os dados
                    dados = line.strip().split(";")
                    if len(dados) == 4:
                        email, password, name, created = dados
                        self.users[email] = (password, name, created)
        except FileNotFoundError:
            # Se o arquivo não existir, cria um vazio
            open(self.filename, "w").close()

    def get_user(self, email):
        if email in self.users:
            return self.users[email]
        else:
            return -1

    def add_user(self, email, password, name):
        if email.strip() not in self.users:
            # Adiciona: (senha, nome, data_criacao)
            self.users[email.strip()] = (password.strip(), name.strip(), DataBase.get_date())
            self.save() # Agora chama a função correta
            return 1
        else:
            return -1

    def validate(self, email, password):
        if email in self.users:
            return self.users[email][0] == password
        return False

    def save(self):
        with open(self.filename, "w") as f:
            for user in self.users:
                # Salva exatamente as 4 informações que o load() espera
                f.write(user + ";" + self.users[user][0] + ";" + self.users[user][1] + ";" + self.users[user][2] + "\n")

    @staticmethod
    def get_date():
        return str(datetime.datetime.now()).split(" ")[0]

