import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QFrame, QHBoxLayout, QSizePolicy
)
from PyQt6.QtCore import Qt


class LoginPage(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login Page")
        self.resize(900, 600)

        main_layout = QHBoxLayout()
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # CONTAINER
        container = QFrame()
        container.setObjectName("container")
        container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        container_layout = QVBoxLayout()
        container_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # LOGIN CARD
        card = QFrame()
        card.setObjectName("card")
        card.setMaximumWidth(350)

        card_layout = QVBoxLayout()

        title = QLabel("Welcome Back")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Login")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # INPUT CONTAINER
        input_container = QFrame()
        input_container.setObjectName("input_container")

        input_layout = QVBoxLayout()

        email_label = QLabel("Email Address")
        email_label.setObjectName("label")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Enter your email")

        password_label = QLabel("Password")
        password_label.setObjectName("label")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Enter your password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        input_layout.addWidget(email_label)
        input_layout.addWidget(self.email)
        input_layout.addWidget(password_label)
        input_layout.addWidget(self.password)

        input_container.setLayout(input_layout)

        login_btn = QPushButton("Login")

        # CONNECT BUTTON
        login_btn.clicked.connect(self.login)

        self.message = QLabel("")
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)

        register_text = QLabel("Don't have an account? Create one")
        register_text.setObjectName("register_text")
        register_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addWidget(input_container)
        card_layout.addWidget(login_btn)
        card_layout.addWidget(self.message)
        card_layout.addWidget(register_text)

        card.setLayout(card_layout)

        container_layout.addWidget(card)
        container.setLayout(container_layout)

        main_layout.addWidget(container)
        self.setLayout(main_layout)

        # STYLES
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

    # LOGIN FUNCTION
    def login(self):
        email = self.email.text()
        password = self.password.text()

        if email == "" or password == "":
            self.message.setText("Please fill all fields")
        else:
            self.message.setText(f"Email: {email} | Password: {password}")
            print("Email:", email)
            print("Password:", password)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = LoginPage()
    window.show()

    sys.exit(app.exec())