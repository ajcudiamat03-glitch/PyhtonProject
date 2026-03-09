import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QFrame, QLabel, QPushButton, QTextEdit,
    QScrollArea, QLineEdit, QFileDialog, QMenu,
    QGridLayout
)
from PyQt6.QtCore import Qt, QPropertyAnimation
from PyQt6.QtGui import QPixmap


# -------------------------
# AVATAR
# -------------------------
class Avatar(QLabel):

    def __init__(self, img, size=40):
        super().__init__()

        pix = QPixmap(img)

        self.setPixmap(pix)
        self.setScaledContents(True)
        self.setFixedSize(size, size)

        self.setStyleSheet(f"""
        border-radius:{size//2}px;
        """)


# -------------------------
# CHAT BUBBLE
# -------------------------
class ChatBubble(QFrame):

    def __init__(self, text, me=True):
        super().__init__()

        layout = QHBoxLayout()

        bubble = QLabel(text)
        bubble.setWordWrap(True)

        if me:
            bubble.setStyleSheet("""
            background:#0a66c2;
            padding:8px;
            border-radius:10px;
            """)
            layout.addStretch()
            layout.addWidget(bubble)

        else:
            bubble.setStyleSheet("""
            background:#333;
            padding:8px;
            border-radius:10px;
            """)
            layout.addWidget(bubble)
            layout.addStretch()

        self.setLayout(layout)


# -------------------------
# COMMENT SYSTEM
# -------------------------
class CommentSection(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.comments = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Write a comment...")

        btn = QPushButton("Comment")
        btn.clicked.connect(self.add_comment)

        layout.addLayout(self.comments)
        layout.addWidget(self.input)
        layout.addWidget(btn)

        self.setLayout(layout)

    def add_comment(self):

        text = self.input.text()

        if text:
            label = QLabel("💬 " + text)
            self.comments.addWidget(label)
            self.input.clear()


# -------------------------
# LIKE BUTTON
# -------------------------
class LikeButton(QPushButton):

    def __init__(self):
        super().__init__()

        self.likes = 0
        self.setText("👍 Like (0)")
        self.clicked.connect(self.add_like)

    def add_like(self):
        self.likes += 1
        self.setText(f"👍 Like ({self.likes})")


# -------------------------
# CHAT WINDOW
# -------------------------
class ChatWindow(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("chat_window")
        self.setFixedSize(300, 350)

        layout = QVBoxLayout()

        title = QLabel("Messenger")

        self.chat_layout = QVBoxLayout()

        container = QWidget()
        container.setLayout(self.chat_layout)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(container)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type message...")

        send = QPushButton("Send")
        send.clicked.connect(self.send_message)

        layout.addWidget(title)
        layout.addWidget(scroll)
        layout.addWidget(self.input)
        layout.addWidget(send)

        self.setLayout(layout)

    def send_message(self):

        text = self.input.text()

        if text:
            bubble = ChatBubble(text, True)
            self.chat_layout.addWidget(bubble)
            self.input.clear()


# -------------------------
# MAIN DASHBOARD
# -------------------------
class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Social Dashboard")
        self.resize(1400, 900)

        main_layout = QVBoxLayout()

        # NAVBAR
        navbar = QFrame()
        navbar.setObjectName("navbar")

        nav_layout = QHBoxLayout()

        self.menu_btn = QPushButton("☰")
        self.menu_btn.clicked.connect(self.toggle_sidebar)

        logo = QLabel("MyApp")

        search = QLineEdit()
        search.setPlaceholderText("Search...")
        search.setFixedWidth(350)

        chat_btn = QPushButton("💬")
        chat_btn.clicked.connect(self.toggle_chat)

        profile_btn = QPushButton("👤")
        profile_btn.clicked.connect(self.change_profile_photo)

        nav_layout.addWidget(self.menu_btn)
        nav_layout.addWidget(logo)
        nav_layout.addStretch()
        nav_layout.addWidget(search)
        nav_layout.addStretch()
        nav_layout.addWidget(chat_btn)
        nav_layout.addWidget(profile_btn)

        navbar.setLayout(nav_layout)

        # BODY
        body_layout = QHBoxLayout()

        # SIDEBAR
        self.sidebar = QFrame()
        self.sidebar.setMaximumWidth(220)

        side_layout = QVBoxLayout()

        self.avatar = Avatar("avatar.png", 80)
        side_layout.addWidget(self.avatar)

        for name in ["Home", "Messages", "Explore", "Profile", "Settings"]:
            btn = QPushButton(name)
            side_layout.addWidget(btn)

        side_layout.addStretch()
        self.sidebar.setLayout(side_layout)

        # FEED
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        feed_container = QWidget()
        feed_layout = QVBoxLayout()

        # CREATE POST
        post_box = QFrame()

        post_layout = QVBoxLayout()

        self.create_post = QTextEdit()
        self.create_post.setPlaceholderText("Create post...")

        upload_btn = QPushButton("Upload Image")
        upload_btn.clicked.connect(self.upload_image)

        self.image_preview = QLabel()

        post_btn = QPushButton("Post")

        post_layout.addWidget(self.create_post)
        post_layout.addWidget(upload_btn)
        post_layout.addWidget(self.image_preview)
        post_layout.addWidget(post_btn)

        post_box.setLayout(post_layout)

        feed_layout.addWidget(post_box)

        # STORIES
        stories_label = QLabel("Stories")
        feed_layout.addWidget(stories_label)

        story_scroll = QScrollArea()
        story_scroll.setWidgetResizable(True)
        story_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        story_container = QWidget()
        story_layout = QHBoxLayout()

        for i in range(10):

            story = QFrame()
            story.setFixedSize(100,140)

            s_layout = QVBoxLayout()

            avatar = Avatar("avatar.png",60)
            avatar.setStyleSheet("""
            border:3px solid #ff0066;
            border-radius:30px;
            """)

            name = QLabel(f"user{i}")

            s_layout.addWidget(avatar,alignment=Qt.AlignmentFlag.AlignCenter)
            s_layout.addWidget(name)

            story.setLayout(s_layout)

            story_layout.addWidget(story)

        story_container.setLayout(story_layout)
        story_scroll.setWidget(story_container)

        feed_layout.addWidget(story_scroll)

        # POSTS
        for i in range(3):

            post = QFrame()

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

            like = LikeButton()

            comment_section = CommentSection()

            share = QPushButton("↗ Share")

            reactions.addWidget(like)
            reactions.addWidget(share)

            p_layout.addLayout(top)
            p_layout.addWidget(text)
            p_layout.addWidget(img)
            p_layout.addLayout(reactions)
            p_layout.addWidget(comment_section)

            post.setLayout(p_layout)

            feed_layout.addWidget(post)

        # PROFILE IMAGE GRID
        grid_label = QLabel("Profile Photos")
        feed_layout.addWidget(grid_label)

        grid = QGridLayout()

        row = 0
        col = 0

        for i in range(9):

            img = QLabel()
            img.setPixmap(QPixmap("post.png"))
            img.setScaledContents(True)
            img.setFixedSize(150,150)

            grid.addWidget(img,row,col)

            col += 1

            if col == 3:
                col = 0
                row += 1

        grid_widget = QWidget()
        grid_widget.setLayout(grid)

        feed_layout.addWidget(grid_widget)

        feed_layout.addStretch()

        feed_container.setLayout(feed_layout)
        scroll.setWidget(feed_container)

        # RIGHT SIDEBAR
        right_sidebar = QFrame()

        right_layout = QVBoxLayout()

        right_layout.addWidget(QLabel("People you may know"))

        for i in range(3):
            card = QFrame()
            card.setFixedHeight(80)
            right_layout.addWidget(card)

        right_layout.addStretch()

        right_sidebar.setLayout(right_layout)

        body_layout.addWidget(self.sidebar,1)
        body_layout.addWidget(scroll,3)
        body_layout.addWidget(right_sidebar,1)

        main_layout.addWidget(navbar)
        main_layout.addLayout(body_layout)

        self.setLayout(main_layout)

        # CHAT
        self.chat = ChatWindow()
        self.chat.move(1050,520)
        self.chat.hide()

    # -------------------------
    # FUNCTIONS
    # -------------------------
    def toggle_sidebar(self):

        width = self.sidebar.width()

        new_width = 0 if width > 0 else 220

        self.anim = QPropertyAnimation(self.sidebar, b"maximumWidth")
        self.anim.setDuration(300)
        self.anim.setStartValue(width)
        self.anim.setEndValue(new_width)
        self.anim.start()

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

    def change_profile_photo(self):

        file,_ = QFileDialog.getOpenFileName(self,"Select Photo","","Images (*.png *.jpg *.jpeg)")

        if file:
            pix = QPixmap(file)
            self.avatar.setPixmap(pix)


# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = Dashboard()
    window.show()

    sys.exit(app.exec())