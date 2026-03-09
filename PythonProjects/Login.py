import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QFrame, QLabel, QPushButton, QTextEdit,
    QScrollArea, QLineEdit, QFileDialog, QMenu
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap


class Avatar(QLabel):
    def __init__(self, img):
        super().__init__()
        pix = QPixmap(img)
        self.setPixmap(pix)
        self.setScaledContents(True)
        self.setFixedSize(40, 40)
        self.setObjectName("avatar")


class ChatWindow(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("chat_window")
        self.setFixedSize(300, 350)

        layout = QVBoxLayout()

        title = QLabel("Messenger")

        self.messages = QTextEdit()
        self.messages.setReadOnly(True)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type message...")

        send = QPushButton("Send")
        send.clicked.connect(self.send_message)

        layout.addWidget(title)
        layout.addWidget(self.messages)
        layout.addWidget(self.input)
        layout.addWidget(send)

        self.setLayout(layout)

    def send_message(self):
        text = self.input.text()
        if text:
            self.messages.append("You: " + text)
            self.input.clear()


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Social Dashboard")
        self.resize(1400, 900)

        main_layout = QVBoxLayout()

        # ======================
        # NAVBAR
        # ======================
        navbar = QFrame()
        navbar.setObjectName("navbar")

        nav_layout = QHBoxLayout()

        self.menu_btn = QPushButton("☰")
        self.menu_btn.clicked.connect(self.toggle_sidebar)

        logo = QLabel("MyApp")
        logo.setObjectName("logo")

        search = QLineEdit()
        search.setPlaceholderText("Search...")
        search.setObjectName("search")
        search.setFixedWidth(350)

        # Notifications
        notif_btn = QPushButton("🔔 3")
        notif_menu = QMenu()
        notif_menu.addAction("John liked your post")
        notif_menu.addAction("Anna commented")
        notif_menu.addAction("New follower")
        notif_btn.setMenu(notif_menu)

        # Profile
        profile_btn = QPushButton("👤")
        profile_menu = QMenu()
        profile_menu.addAction("View Profile")
        profile_menu.addAction("Settings")
        profile_menu.addAction("Logout")
        profile_btn.setMenu(profile_menu)

        chat_btn = QPushButton("💬")
        chat_btn.clicked.connect(self.toggle_chat)

        nav_layout.addWidget(self.menu_btn)
        nav_layout.addWidget(logo)

        nav_layout.addStretch()
        nav_layout.addWidget(search)
        nav_layout.addStretch()

        nav_layout.addWidget(chat_btn)
        nav_layout.addWidget(notif_btn)
        nav_layout.addWidget(profile_btn)

        navbar.setLayout(nav_layout)

        # ======================
        # BODY
        # ======================
        body_layout = QHBoxLayout()

        # ======================
        # SIDEBAR
        # ======================
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setMaximumWidth(220)

        side_layout = QVBoxLayout()

        avatar = Avatar("avatar.png")
        side_layout.addWidget(avatar)

        for name in ["Home", "Messages", "Explore", "Profile", "Settings"]:
            btn = QPushButton(name)
            btn.setObjectName("menu_btn")
            side_layout.addWidget(btn)

        side_layout.addStretch()
        self.sidebar.setLayout(side_layout)

        # ======================
        # FEED (SCROLLABLE)
        # ======================
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        feed_container = QWidget()
        feed_layout = QVBoxLayout()

        # ======================
        # CREATE POST
        # ======================
        post_box = QFrame()
        post_box.setObjectName("post_box")

        post_layout = QVBoxLayout()

        self.create_post = QTextEdit()
        self.create_post.setPlaceholderText("Create post...")
        self.create_post.setFixedHeight(100)

        upload_btn = QPushButton("Upload Image")
        upload_btn.clicked.connect(self.upload_image)

        self.image_preview = QLabel()
        self.image_preview.setScaledContents(True)

        post_btn = QPushButton("Post")

        post_layout.addWidget(self.create_post)
        post_layout.addWidget(upload_btn)
        post_layout.addWidget(self.image_preview)
        post_layout.addWidget(post_btn)

        post_box.setLayout(post_layout)

        feed_layout.addWidget(post_box)

        # ======================
        # STORIES
        # ======================
        stories_label = QLabel("Stories")
        feed_layout.addWidget(stories_label)

        stories_layout = QHBoxLayout()

        for i in range(6):

            story = QFrame()
            story.setObjectName("story")
            story.setFixedSize(120, 180)

            s_layout = QVBoxLayout()

            avatar = Avatar("avatar.png")
            name = QLabel(f"User{i+1}")

            s_layout.addWidget(avatar)
            s_layout.addWidget(name)
            story.setLayout(s_layout)

            stories_layout.addWidget(story)

        stories_frame = QFrame()
        stories_frame.setLayout(stories_layout)

        feed_layout.addWidget(stories_frame)

        # ======================
        # POSTS
        # ======================
        for i in range(4):

            post = QFrame()
            post.setObjectName("post")

            p_layout = QVBoxLayout()

            top = QHBoxLayout()

            avatar = Avatar("avatar.png")
            name = QLabel("James Morris")

            top.addWidget(avatar)
            top.addWidget(name)
            top.addStretch()

            text = QLabel("This is a sample social media post.")

            img = QLabel()
            img.setPixmap(QPixmap("post.png"))
            img.setScaledContents(True)
            img.setFixedHeight(200)

            reactions = QHBoxLayout()

            like = QPushButton("👍 Like")
            comment = QPushButton("💬 Comment")
            share = QPushButton("↗ Share")

            reactions.addWidget(like)
            reactions.addWidget(comment)
            reactions.addWidget(share)

            p_layout.addLayout(top)
            p_layout.addWidget(text)
            p_layout.addWidget(img)
            p_layout.addLayout(reactions)

            post.setLayout(p_layout)

            feed_layout.addWidget(post)

        feed_layout.addStretch()

        feed_container.setLayout(feed_layout)
        scroll.setWidget(feed_container)

        # ======================
        # RIGHT SIDEBAR
        # ======================
        right_sidebar = QFrame()
        right_sidebar.setObjectName("rightbar")

        right_layout = QVBoxLayout()

        right_layout.addWidget(QLabel("People you may know"))

        for i in range(3):
            card = QFrame()
            card.setObjectName("card")
            card.setFixedHeight(80)
            right_layout.addWidget(card)

        right_layout.addStretch()

        right_sidebar.setLayout(right_layout)

        # ADD TO BODY
        body_layout.addWidget(self.sidebar, 1)
        body_layout.addWidget(scroll, 3)
        body_layout.addWidget(right_sidebar, 1)

        main_layout.addWidget(navbar)
        main_layout.addLayout(body_layout)

        self.setLayout(main_layout)

        # ======================
        # CHAT WINDOW
        # ======================
        self.chat = ChatWindow()
        self.chat.move(1050, 520)
        self.chat.hide()

        # ======================
        # STYLE
        # ======================
        self.setStyleSheet("""

        QWidget{
            background:rgba(30,30,30,0.95);
            color:white;
            font-family:Segoe UI;
        }

        #navbar{
            background:rgba(40,40,40,0.9);
            padding:15px;
            border-bottom:1px solid #444;
        }

        #search{
            background:#2a2a2a;
            border:none;
            padding:8px;
            border-radius:15px;
        }

        #sidebar{
            background:rgba(35,35,35,0.9);
            padding:15px;
        }

        #menu_btn{
            background:#333;
            padding:10px;
            border-radius:8px;
        }

        #menu_btn:hover{
            background:#444;
        }

        #post_box{
            background:rgba(40,40,40,0.9);
            padding:15px;
            border-radius:10px;
        }

        QTextEdit{
            background:#2a2a2a;
            border:none;
            padding:10px;
            border-radius:6px;
        }

        QPushButton{
            background:#0a66c2;
            padding:8px;
            border-radius:6px;
        }

        QPushButton:hover{
            background:#004182;
        }

        #story{
            background:#333;
            border-radius:10px;
        }

        #post{
            background:#2a2a2a;
            padding:15px;
            border-radius:10px;
        }

        #card{
            background:#333;
            border-radius:8px;
        }

        #avatar{
            border-radius:20px;
        }

        #chat_window{
            background:#1f1f1f;
            border-radius:10px;
            border:1px solid #444;
        }

        """)

    # ======================
    # FUNCTIONS
    # ======================

    def toggle_sidebar(self):

        if self.sidebar.isVisible():
            self.sidebar.hide()
        else:
            self.sidebar.show()

    def toggle_chat(self):

        if self.chat.isVisible():
            self.chat.hide()
        else:
            self.chat.show()

    def upload_image(self):

        file,_ = QFileDialog.getOpenFileName(self,"Select Image","","Images (*.png *.jpg *.jpeg)")
        if file:
            pix = QPixmap(file)
            self.image_preview.setPixmap(pix)
            self.image_preview.setFixedHeight(200)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = Dashboard()
    window.show()

    sys.exit(app.exec())