import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QFrame, QLabel, QTextEdit, QPushButton,
    QScrollArea, QLineEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap


class Avatar(QLabel):
    def __init__(self, img):
        super().__init__()
        pix = QPixmap(img)
        self.setPixmap(pix)
        self.setFixedSize(40, 40)
        self.setScaledContents(True)
        self.setObjectName("avatar")


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dashboard")
        self.resize(1400, 900)

        main_layout = QVBoxLayout()

        # =========================
        # NAVBAR
        # =========================
        navbar = QFrame()
        navbar.setObjectName("navbar")

        nav_layout = QHBoxLayout()

        logo = QLabel("MyApp")
        logo.setObjectName("logo")

        search = QLineEdit()
        search.setPlaceholderText("Search...")
        search.setObjectName("search")

        nav_layout.addWidget(logo)
        nav_layout.addStretch()
        nav_layout.addWidget(search)

        navbar.setLayout(nav_layout)

        # =========================
        # BODY
        # =========================
        body_layout = QHBoxLayout()

        # =========================
        # LEFT SIDEBAR
        # =========================
        left_sidebar = QFrame()
        left_sidebar.setObjectName("sidebar")

        left_layout = QVBoxLayout()

        avatar = Avatar("avatar.png")  # add image in project folder
        left_layout.addWidget(avatar)

        for i in range(8):
            btn = QPushButton(f"Menu {i+1}")
            btn.setObjectName("menu_btn")
            left_layout.addWidget(btn)

        left_layout.addStretch()
        left_sidebar.setLayout(left_layout)

        # =========================
        # CENTER FEED (SCROLLABLE)
        # =========================
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        feed_container = QWidget()
        feed_layout = QVBoxLayout()

        # CREATE POST
        post_box = QFrame()
        post_box.setObjectName("post_box")
        post_layout = QVBoxLayout()

        create_post = QTextEdit()
        create_post.setPlaceholderText("Create post...")
        create_post.setFixedHeight(120)

        post_btn = QPushButton("Post")

        post_layout.addWidget(QLabel("Create Post"))
        post_layout.addWidget(create_post)
        post_layout.addWidget(post_btn)

        post_box.setLayout(post_layout)

        feed_layout.addWidget(post_box)

        # STORIES
        stories_label = QLabel("Stories")
        feed_layout.addWidget(stories_label)

        stories = QHBoxLayout()

        for i in range(4):
            story = QFrame()
            story.setObjectName("story")
            story.setFixedSize(120, 180)
            stories.addWidget(story)

        stories_frame = QFrame()
        stories_frame.setLayout(stories)

        feed_layout.addWidget(stories_frame)

        # SAMPLE POSTS
        for i in range(5):
            post = QFrame()
            post.setObjectName("post")

            p_layout = QVBoxLayout()

            top = QHBoxLayout()

            avatar = Avatar("avatar.png")
            name = QLabel("James Morris")

            top.addWidget(avatar)
            top.addWidget(name)
            top.addStretch()

            text = QLabel("This is a sample post content.")

            img = QLabel()
            img.setPixmap(QPixmap("post.png"))
            img.setScaledContents(True)
            img.setFixedHeight(200)

            p_layout.addLayout(top)
            p_layout.addWidget(text)
            p_layout.addWidget(img)

            post.setLayout(p_layout)

            feed_layout.addWidget(post)

        feed_layout.addStretch()

        feed_container.setLayout(feed_layout)
        scroll.setWidget(feed_container)

        # =========================
        # RIGHT SIDEBAR
        # =========================
        right_sidebar = QFrame()
        right_sidebar.setObjectName("rightbar")

        right_layout = QVBoxLayout()

        right_layout.addWidget(QLabel("Recently Viewed"))

        for i in range(4):
            card = QFrame()
            card.setObjectName("card")
            card.setFixedHeight(120)
            right_layout.addWidget(card)

        right_layout.addStretch()

        right_layout.addWidget(QLabel("People you may know"))

        for i in range(3):
            person = QFrame()
            person.setObjectName("card")
            person.setFixedHeight(80)
            right_layout.addWidget(person)

        right_sidebar.setLayout(right_layout)

        # =========================
        # ADD TO BODY
        # =========================
        body_layout.addWidget(left_sidebar, 1)
        body_layout.addWidget(scroll, 3)
        body_layout.addWidget(right_sidebar, 1)

        main_layout.addWidget(navbar)
        main_layout.addLayout(body_layout)

        self.setLayout(main_layout)

        # =========================
        # DARK MODE STYLE
        # =========================
        self.setStyleSheet("""

        QWidget{
            background:#1e1e1e;
            color:white;
            font-family:Segoe UI;
        }

        #navbar{
            background:#2b2b2b;
            padding:15px;
            border-bottom:1px solid #444;
        }

        #logo{
            font-size:18px;
            font-weight:bold;
        }

        #search{
            background:#3a3a3a;
            border:none;
            padding:8px;
            border-radius:15px;
            color:white;
            min-width:250px;
        }

        #sidebar{
            background:#252525;
            padding:15px;
            border-right:1px solid #333;
        }

        #menu_btn{
            background:#3a3a3a;
            padding:10px;
            border-radius:8px;
        }

        #menu_btn:hover{
            background:#4a4a4a;
        }

        #rightbar{
            background:#252525;
            padding:15px;
            border-left:1px solid #333;
        }

        #post_box{
            background:#2b2b2b;
            padding:15px;
            border-radius:10px;
        }

        QTextEdit{
            background:#3a3a3a;
            border:none;
            border-radius:6px;
            padding:10px;
            color:white;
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
            background:#3a3a3a;
            border-radius:10px;
        }

        #post{
            background:#2b2b2b;
            padding:15px;
            border-radius:10px;
        }

        #card{
            background:#3a3a3a;
            border-radius:8px;
        }

        #avatar{
            border-radius:20px;
        }

        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Dashboard()
    window.show()
    sys.exit(app.exec())