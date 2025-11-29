from app.interface import *

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Load stylesheet from path
    # path = resource_path()
    # style_path = os.path.normpath(os.path.join(path, "style.qss"))
    # file = QFile(style_path)

    # Load stylesheet from resources
    file = QFile(":/stylesheet/style.qss")
    if file.open(QFile.ReadOnly | QFile.Text):
        stream = QTextStream(file)
        style_sheet = stream.readAll()
        app.setStyleSheet(style_sheet)  # Apply to the entire application
        file.close()

    window = MainWindow()

    sys.exit(app.exec())