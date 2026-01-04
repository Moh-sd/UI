import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QGroupBox,
    QCheckBox, QStatusBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QShortcut, QKeySequence


# ================= CAMERA TILE =================
class CameraTile(QWidget):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.online = False

        self.video = QLabel("NO SIGNAL")
        self.video.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video.setStyleSheet("background:black; color:#777;")

        self.title = QLabel(name)
        self.title.setStyleSheet("""
            QLabel {
                background-color: rgba(0,0,0,160);
                color: white;
                padding: 4px;
                font-weight: bold;
            }
        """)

        self.status = QLabel("● OFFLINE")
        self.status.setStyleSheet("color:red; font-size:12px;")

        top = QHBoxLayout()
        top.addWidget(self.title)
        top.addStretch()
        top.addWidget(self.status)

        layout = QVBoxLayout()
        layout.setContentsMargins(2, 2, 2, 2)
        layout.addLayout(top)
        layout.addWidget(self.video)

        self.setLayout(layout)
        self.setMinimumSize(400, 300)

    def set_online(self, state):
        self.online = state
        if state:
            self.status.setText("● ONLINE")
            self.status.setStyleSheet("color:lightgreen;")
            self.video.setText("STREAMING...")
        else:
            self.status.setText("● OFFLINE")
            self.status.setStyleSheet("color:red;")
            self.video.setText("NO SIGNAL")


# ================= MAIN WINDOW =================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Video Management System")
        self.showFullScreen()

        self.init_video_wall()
        self.init_side_panel()
        self.init_layout()
        self.init_shortcuts()
        self.init_statusbar()

    # ===== VIDEO WALL =====
    def init_video_wall(self):
        self.cam1 = CameraTile("Camera CH1")
        self.cam2 = CameraTile("Camera CH2")

        self.grid = QGridLayout()
        self.grid.setSpacing(6)
        self.grid.addWidget(self.cam1, 0, 0)
        self.grid.addWidget(self.cam2, 0, 1)

        self.video_wall = QWidget()
        self.video_wall.setLayout(self.grid)

    # ===== SIDE PANEL =====
    def init_side_panel(self):
        self.side_panel = QGroupBox("Control Panel")

        self.ip = QLineEdit()
        self.ip.setPlaceholderText("Camera IP")

        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        self.connect_btn = QPushButton("CONNECT STREAMS")
        self.connect_btn.clicked.connect(self.connect_streams)

        self.single_btn = QPushButton("1 Camera View")
        self.dual_btn = QPushButton("2 Camera View")

        self.single_btn.clicked.connect(self.single_view)
        self.dual_btn.clicked.connect(self.dual_view)

        self.ai_toggle = QCheckBox("Enable AI Tracking")

        layout = QVBoxLayout()
        for label, widget in [
            ("IP Address", self.ip),
            ("Username", self.user),
            ("Password", self.password),
        ]:
            layout.addWidget(QLabel(label))
            layout.addWidget(widget)

        layout.addWidget(self.connect_btn)
        layout.addSpacing(10)
        layout.addWidget(self.single_btn)
        layout.addWidget(self.dual_btn)
        layout.addSpacing(10)
        layout.addWidget(self.ai_toggle)
        layout.addStretch()

        self.side_panel.setLayout(layout)

    # ===== MAIN LAYOUT =====
    def init_layout(self):
        main = QHBoxLayout()
        main.addWidget(self.video_wall, 4)
        main.addWidget(self.side_panel, 1)

        container = QWidget()
        container.setLayout(main)
        self.setCentralWidget(container)

    # ===== STATUS BAR =====
    def init_statusbar(self):
        bar = QStatusBar()
        bar.showMessage("System Ready")
        self.setStatusBar(bar)

    # ===== SHORTCUTS =====
    def init_shortcuts(self):
        QShortcut(QKeySequence(Qt.Key.Key_End), self, activated=self.close)

    # ===== LOGIC PLACEHOLDERS =====
    def connect_streams(self):
        self.cam1.set_online(True)
        self.cam2.set_online(True)
        self.statusBar().showMessage("Streams Connected")

    def single_view(self):
        self.clear_grid()
        self.grid.addWidget(self.cam1, 0, 0, 1, 2)
        self.cam2.hide()
        self.cam1.show()
        self.statusBar().showMessage("Single Camera View")

    def dual_view(self):
        self.clear_grid()
        self.grid.addWidget(self.cam1, 0, 0)
        self.grid.addWidget(self.cam2, 0, 1)
        self.cam1.show()
        self.cam2.show()
        self.statusBar().showMessage("Dual Camera View")

    def clear_grid(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().setParent(None)


# ================= RUN =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("""
        QWidget { font-family: Arial; font-size: 13px; }
        QGroupBox { font-weight: bold; }
        QPushButton {
            background-color: #2c2c2c;
            color: white;
            padding: 6px;
            border-radius: 4px;
        }
        QPushButton:hover { background-color: #444; }
        QLineEdit {
            background-color: #1e1e1e;
            color: white;
            padding: 4px;
        }
    """)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
