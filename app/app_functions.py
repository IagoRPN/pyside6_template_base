import json
from app.qt_core import *
from app.error_handler import *
from datetime import datetime
from app.security import *

class ManufactureRegisterManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._dict = {
                "id": 0,
                "device": 0,
                "model": "",
                "mac_address_eth": "",
                "mac_address_sta": "",
                "is_draft": True,
                "print_counter": 0
            }
        return cls._instance

    def set(self, data: dict):
        try:
            self._dict["device"] = data.get("device_id")
            self._dict["model"] = data.get("model")
            self._dict["mac_address_eth"] = data.get("mac_address_eth")
            self._dict["mac_address_sta"] = data.get("mac_address_sta")
            self._dict["is_draft"] = data.get("is_draft")
            self._dict["id"] = data.get("id")
            self._dict["print_counter"] = data.get("print_counter")
            return True
        except Exception as e:
            app_functions_emitter.debug(e, None)
            return False

    def get(self):
        return self._dict

    def get_value(self, key, default=None):
        return self._dict.get(key, default)

    def clear(self):
        self._dict = {
            "device": 0,
            "model": "",
            "mac_address_eth": "",
            "mac_address_sta": "",
            "is_draft": True,
            "print_counter": 0
        }

manufacture_register_manager = ManufactureRegisterManager()

class PageStateManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._page_error_flag = False
            cls._instance._active_page = ""
        return cls._instance

    def set_page_error_flag(self, is_active):
        self._page_error_flag = is_active

    def get_page_error_flag(self):
        return self._page_error_flag

    def set_active_page(self, page_name: str):
        self._active_page = page_name

    def get_active_page_name(self):
        return self._active_page

page_state_manager = PageStateManager()

#************************************************************
def remove_none(obj):
    """
    Recursively remove all None values from dicts and lists.
    Returns a new object with the same structure, but without any None values.
    """
    if isinstance(obj, dict):
        return {k: remove_none(v) for k, v in obj.items() if v is not None}
    elif isinstance(obj, list):
        return [remove_none(v) for v in obj if v is not None]
    elif obj is None:
        return None
    else:
        return obj

def updateButtonStyle(button, button_str, is_connected):
    button.setText(button_str)
    if is_connected:
        button.setStyleSheet(f"QPushButton{{background-color: rgb(0,150,50);}}")
    else:
        button.setStyleSheet(f"QPushButton{{background-color: rgb(150,0,50);}}")

def import_print_label(self):
    file_path, _ = QFileDialog.getOpenFileName(self, "Selecione o arquivo da impressora", os.getcwd(), "*.dat")

    if file_path:
        path = local_path()
        destination_folder = os.path.join(path, "etiqueta")
        os.makedirs(destination_folder, exist_ok=True)

        # Copy file
        destination_path = os.path.join(destination_folder, os.path.basename(file_path))
        try:
            shutil.copy(file_path, destination_path)
            print(f"File copied to: {destination_path}")
        except Exception as e:
            print(f"Error copying file: {e}")               
    
def import_firmware_file(self):
    from app.section_functions import login_manager
    model_folder = login_manager.login_dict.get("model")
    partnumber_folder = login_manager.login_dict.get("partnumber")
    file_path, _ = QFileDialog.getOpenFileName(self, "Selecione o arquivo de firmware", os.getcwd(), "*.s37")

    if file_path:
        path = local_path()
        destination_folder = os.path.join(path, f"firmware\\{model_folder}\\{partnumber_folder}")
        os.makedirs(destination_folder, exist_ok=True)

        # Copy file
        destination_path = os.path.join(destination_folder, os.path.basename(file_path))
        try:
            shutil.copy(file_path, destination_path)
            print(f"File copied to: {destination_path}")
        except Exception as e:
            print(f"Error copying file: {e}")

def save_test_parameters_json(ui, data):
    filename = "application\\parameters.json"
    try:
        app_folder = local_path()
        with open(os.path.join(app_folder, filename), "w") as f:
            f.write(data)
    except Exception as e:
        debug_message = app_functions_emitter.debug
        debug_message(str(e), None)

def read_test_parameters_json(ui):
    filename = "application\\parameters.json"
    try:
        app_folder = local_path()
        with open(os.path.join(app_folder, filename), "r") as f:
            data = f.read()
        return data
    except Exception as e:
        debug_message = app_functions_emitter.debug
        debug_message(str(e), None)

def unlock_message_handler(lineEdit, button):             
    lineEdit.setEnabled(bool(False))
    button.setEnabled(bool(True))
    button.setText("Clique aqui para destravar")
    button.setStyleSheet(u"QPushButton {background-color: #DE3333}")
    lineEdit.clear()

def page_handler(lineEdit, button, label):             
    lineEdit.setEnabled(bool(True))
    button.setEnabled(bool(False))
    button.setText("")
    label.clear()
    label.setStyleSheet(u"QLabel: {background-color: #10294a;}")
    button.setStyleSheet(u"QPushButton {background-color: #10294a;}")
    lineEdit.setFocus()

class functionsEmitter(QObject):
    _instance = None
    unlock_message_emitter = Signal(object, object)
    page_handler_emitter = Signal(object, object, object)
    debug_emitter = Signal(str, str)

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        super().__init__()
        self.unlock_message_emitter.connect(self.unlock_message_handler)
        self.page_handler_emitter.connect(self.page_handler)
        self.debug_emitter.connect(self.debug_view)
        self._initialized = True
        
    def setup(self, parent):
        self.ui = parent.ui
        
    def unlock(self, lineEdit, button):
        self.unlock_message_emitter.emit(lineEdit, button)
    
    def page(self, lineEdit, button, label):
        self.page_handler_emitter.emit(lineEdit, button, label)
        
    def debug(self, message, status):
        self.debug_emitter.emit(message, status)

    def unlock_message_handler(self, lineEdit, button):             
        lineEdit.setEnabled(bool(False))
        button.setEnabled(bool(True))
        button.setText("Clique aqui para destravar")
        button.setStyleSheet(u"QPushButton {background-color: #DE3333}")
        lineEdit.clear()

    def page_handler(self, lineEdit, button, label):             
        lineEdit.setEnabled(bool(True))
        button.setEnabled(bool(False))
        button.setText("")
        label.clear()
        label.setStyleSheet(u"QLabel: {background-color: #10294a;}")
        button.setStyleSheet(u"QPushButton {background-color: #10294a;}")
        lineEdit.setFocus()
        
    def debug_view(self, message, status):
        if self.ui.actionEnable_Debug.isChecked():
            if status == "clear":
                self.ui.debug_cmd.clear()
                self.ui.debug.clear()
            elif status == "cmd":
                self.ui.debug_cmd.append(message)
            else:
                self.ui.debug.append(message)
        else:
            return

app_functions_emitter = functionsEmitter()
