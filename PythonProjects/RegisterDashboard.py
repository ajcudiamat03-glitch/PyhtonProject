import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QFrame, QHBoxLayout, QSizePolicy
)
from PyQt6.QtCore import Qt


class RegisterPage(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Register Page")
        self.resize(900, 600)

        main_layout = QHBoxLayout()
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # CONTAINER
        container = QFrame()
        container.setObjectName("container")
        container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        container_layout = QVBoxLayout()
        container_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # CARD
        card = QFrame()
        card.setObjectName("card")
        card.setMaximumWidth(350)

        card_layout = QVBoxLayout()

        title = QLabel("Create Account")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Register")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # INPUT CONTAINER
        input_container = QFrame()
        input_container.setObjectName("input_container")

        input_layout = QVBoxLayout()

        # NAME
        name_label = QLabel("Full Name")
        name_label.setObjectName("label")

        self.name = QLineEdit()
        self.name.setPlaceholderText("Enter your name")

        # EMAIL
        email_label = QLabel("Email Address")
        email_label.setObjectName("label")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Enter your email")

        # PASSWORD
        password_label = QLabel("Password")
        password_label.setObjectName("label")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Enter your password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        # CONFIRM PASSWORD
        confirm_label = QLabel("Confirm Password")
        confirm_label.setObjectName("label")

        self.confirm = QLineEdit()
        self.confirm.setPlaceholderText("Confirm password")
        self.confirm.setEchoMode(QLineEdit.EchoMode.Password)

        input_layout.addWidget(name_label)
        input_layout.addWidget(self.name)

        input_layout.addWidget(email_label)
        input_layout.addWidget(self.email)

        input_layout.addWidget(password_label)
        input_layout.addWidget(self.password)

        input_layout.addWidget(confirm_label)
        input_layout.addWidget(self.confirm)

        input_container.setLayout(input_layout)

        register_btn = QPushButton("Register")
        register_btn.clicked.connect(self.register)

        self.message = QLabel("")
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)

        login_text = QLabel("Already have an account? Login")
        login_text.setObjectName("register_text")
        login_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addWidget(input_container)
        card_layout.addWidget(register_btn)
        card_layout.addWidget(self.message)
        card_layout.addWidget(login_text)

        card.setLayout(card_layout)

        container_layout.addWidget(card)
        container.setLayout(container_layout)

        main_layout.addWidget(container)
        self.setLayout(main_layout)

        # STYLE
        self.setStyleSheet("""
        QWidget{
            background:#f4f6f9;
            font-family:Arial;
        }

        #container{
            background:#d6e4ff;
            padding:40px;
            border-radius:10px;
        }

        #card{
            background:white;
            padding:30px;
            border-radius:12px;
        }

        #input_container{
            background:#fafafa;
            padding:10px;
            border-radius:8px;
        }

        #title{
            font-size:26px;
            font-weight:bold;
            color:black;
        }

        #subtitle{
            color:gray;
            margin-bottom:10px;
        }

        #label{
            font-size:14px;
            font-weight:bold;
            margin-top:6px;
            color:black;
        }

        QLineEdit{
            padding:10px;
            border:1px solid #ccc;
            border-radius:6px;
            margin-bottom:12px;
            color:black;
            background:white;
        }

        QPushButton{
            background:#4a90e2;
            color:white;
            padding:10px;
            border:none;
            border-radius:6px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#357abd;
        }

        #register_text{
            font-size:12px;
            color:#4a90e2;
            margin-top:10px;
        }
        """)

    def register(self):

        name = self.name.text()
        email = self.email.text()
        password = self.password.text()
        confirm = self.confirm.text()

        if name == "" or email == "" or password == "" or confirm == "":
            self.message.setText("Please fill all fields")

        elif password != confirm:
            self.message.setText("Passwords do not match")

        else:
            self.message.setText("Account created successfully!")
            print("Name:", name)
            print("Email:", email)
            print("Password:", password)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = RegisterPage()
    window.show()

    sys.exit(app.exec())