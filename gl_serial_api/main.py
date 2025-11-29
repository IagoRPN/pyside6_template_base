#pip install pyside6

from qt_core import *
import sys
import os
import json
import threading
import time
import queue

from gui.pages.ui_pages import Ui_application_pages
from gui.windows.main_window.ui_main_window import UI_MainWindow
from serial_functions import *
from PySide6.QtCore import QThread, Signal

# ports = serial.tools.list_ports.comports()
# print("Available COM ports:")
# for port in ports:
#     print(f"{port.device}: {port.description}")

# # Await user input for COM port
# com_port = input("Enter COM port (e.g., COM3): ")

# running = True  # Global flag

# def on_serial_data(data):
#     global running
#     print("Received:", data)
#     if "stop" in data:
#         running = False

# reader = serial_handler.connect_serial(com_port, 115200)

# reader.write_data("{\"start\": 1}\r\n")

# if reader.ser and reader.ser.is_open:
#     print(f"Serial connection established on {com_port}.")
# else:
#     print(f"Failed to open serial connection on {com_port}.")

# try:
#     counter = 10
#     while running:
#         time.sleep(1)
#         counter -= 1
#         if counter <= 0:
#             running = False
# except KeyboardInterrupt:
#     print("Exiting...")
# finally:
#     reader.write_data("{\"start\": 0}\r\n")
#     reader.stop()

class DataThread(QThread):
    data_received = Signal(str)
    def __init__(self, text_viewer, data_queue, parent=None):
        super().__init__(parent)
        self.text_viewer = text_viewer
        self.data_queue = data_queue
        self.running = True

    def run(self):
        while self.running:
            try:
                data = self.data_queue.get(timeout=0.1)
                self.data_received.emit(data)
            except queue.Empty:
                continue

    def stop(self):
        self.running = False
        self.wait()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        app_path = os.path.abspath(os.getcwd())
        folder = "gui/images/icons"
        path = os.path.join(app_path, folder)
        icon_path = os.path.normpath(os.path.join(path, "icon_gl.ico"))

        self.setWindowTitle("Serial reader")
        self.setWindowIcon(QIcon(icon_path))

        # SETUP MAIN WINDOW
        self.ui = UI_MainWindow()
        self.ui.setup_ui(self)

        self.ui.ui_pages.bt_connect_serial.clicked.connect(self.toggle_button)
        self.ui.ui_pages.bt_refresh_serial.clicked.connect(self.toggle_button)
        self.ui.ui_pages.bt_page_1.clicked.connect(self.toggle_button)
        self.ui.ui_pages.bt_page_2.clicked.connect(self.toggle_button)
        self.ui.ui_pages.bt_start.clicked.connect(self.toggle_button)
        self.ui.ui_pages.bt_clean.clicked.connect(self.toggle_button)

        self.refresh_comports()
        self.show()
        
        self.serialPrinter = None
        self.serialQueue = queue.Queue()
        self.serial_data_thread = DataThread(self.ui.ui_pages.textBrowser, self.serialQueue)
        self.serial_data_thread.data_received.connect(self.append_to_text_viewer)

    def toggle_button(self):        
        if self.sender() == self.ui.ui_pages.bt_refresh_serial:
            self.ui.ui_pages.combo_box_comport.clear()
            ports = list_serial_ports()
            for port in ports:
                self.ui.ui_pages.combo_box_comport.addItem(port.description)

        if self.sender() == self.ui.ui_pages.bt_connect_serial:
            if self.serialPrinter and self.serialPrinter.is_open():
                self.serialPrinter.stop()
                self.serial_data_thread.stop()
                self.serialPrinter = None
                self.ui.ui_pages.bt_connect_serial.setText("DISCONNECTED")
                self.ui.ui_pages.bt_connect_serial.setStyleSheet("background-color: red; color: white;")
            else:
                port_device = self.ui.ui_pages.combo_box_comport.currentData()
                self.serialPrinter = SerialController(port_device, 115200, self.on_serial_data)
                self.serial_data_thread.start()
                self.ui.ui_pages.bt_connect_serial.setText("CONNECTED")
                self.ui.ui_pages.bt_connect_serial.setStyleSheet("background-color: green; color: white;")

        if self.sender() == self.ui.ui_pages.bt_page_1:
            self.ui.pages.setCurrentWidget(self.ui.ui_pages.page_1)

        if self.sender() == self.ui.ui_pages.bt_page_2:
            self.ui.pages.setCurrentWidget(self.ui.ui_pages.page_2)
            
        if self.sender() == self.ui.ui_pages.bt_start:
            if self.ui.ui_pages.bt_start.text() == "START":
                self.serialPrinter.write_data("{\"start\": 1}\r\n")
                self.ui.ui_pages.bt_start.setText("STOP")
            elif self.ui.ui_pages.bt_start.text() == "STOP":
                self.serialPrinter.write_data("{\"start\": 0}\r\n")
                self.ui.ui_pages.bt_start.setText("START")
                
        if self.sender() == self.ui.ui_pages.bt_clean:
            self.ui.ui_pages.textBrowser.clear()


    def refresh_comports(self):
        self.ui.ui_pages.combo_box_comport.clear()
        ports = list_serial_ports()
        for port in ports:
            if "COM" in port.description:
                self.ui.ui_pages.combo_box_comport.addItem(port.description, port.device)

    def append_to_text_viewer(self, data):
        self.ui.ui_pages.textBrowser.append(data)

    def closeEvent(self, event):
        self.serial_data_thread.stop()
        super().closeEvent(event)

    def on_serial_data(self, data):
        global running
        self.serialQueue.put(data)
        print("Received:", data)
        if "stop" in data:  # Example: stop if "stop" is received
            running = False

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())