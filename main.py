# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon


app = QApplication(sys.argv)

trayicon = QSystemTrayIcon(QIcon('adhan.png'), parent = app)
trayicon.show()

menu = QMenu()

exitAction = menu.addAction('Exit')
exitAction.triggered.connect(app.quit)

trayicon.setContextMenu(menu)

sys.exit(app.exec())
