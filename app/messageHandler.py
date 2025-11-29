import os
import json
from app.qt_core import *

dict_message = {
    "awaiting_device_id": "Enter a Device ID",
    "awaiting_laser_command": "Awaiting laser command",
    "login_screen": "PÁGINA INICIAL",
    "printer_screen": "Impressão da Etiqueta de Ultrassom",
    "laser_screen": "Gravação a Laser",
    "shipment_screen": "Expedição",
    "no_internet_connection": "1# Verifique a conexão com a internet",
    "no_printer_connection": "2# Verifique a conexão com a impressora",
    "no_login": "3# é necessário realizar login primeiro",
    "model_device_id_unmantch": "4# Modelo do dispositivo não é igual ao\r\nmodelo selecionado",
    "draft_is_true": "5# Registro do dispositivo ainda em draft",
    "ultrassom_label_true": "6# Etiqueta de ultrassom já impressa\r\nContate o administrador",
    "laser_true": "7# Laser já gravado\r\nContate o administrador",
    "device_id_not_numeric": "8# Device ID não númerico",
    "device_id_out_range": "9# Valor fora do range",
    "no_register_found": "10# Nenhum registro do\r\n dispositivo encontrado",
    "ultrassom_success": "Imprimindo etiqueta de ultrassom",
    "ultrassom_label_false": "11# Etiqueta de ultrassom não foi impressa",
    "laser_false": "12# Dispositivo ainda não foi gravado laser",
    "device_ready_to_ship": "Dispositivo OK para expedir",
    "device_org_not_match": "13# Não é possível continuar com o registro\r\n ou impressão da etiqueta,\r\no dispositivo já foi transferido\r\n para outra organização.",
    "device_flag_false": "Flag false",
    "no_flags_created": "14# Dispositivo sem nenhuma flag criada",
    "laser_mark_success": "15# Laser garvado com sucesso",
    "laser_command_incompatible": "16# Comando de laser incompatível com part number selecionado",
    "laser_command_not_received": "17# Comando de laser não recebido",
    "functional_test_not_found": "18# Registro de teste funcional\r\n não encontrado",
    "device_already_dispatched":"19# Dispositivo já foi expedido\r\ncontate o administrador",
    "reset_flag_page":"Reset de flags",
    "invalid_device_id":"20# Device ID inválido",
    "invalid_org_id":"21# Org ID inválido"
}

def print_message(device_id: str, text: str, label: QLabel, success:bool = False):
        message = f"Device ID: {device_id}\n Mensagem:\n"
        message = message + text
        if success:
                label.setStyleSheet(u"QLabel {background-color: #00B333; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                label.setText(message)
        else:
                label.setStyleSheet(u"QLabel {background-color: #DE3333;; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                label.setText(message)

def awaiting_message(text: str, label: QLabel, success:bool = False):
        message = text
        if success:
                label.setStyleSheet(u"QLabel {background-color: #00B333; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                label.setText(message)
        else:
                label.setStyleSheet(u"QLabel {background-color: #DE3333;; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                label.setText(message)

class messageEmitter(QObject):
    _instance = None
    awaiting_message_emitter = Signal(str, object, bool)
    print_message_emitter = Signal(str, str, object, bool)

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        super().__init__()
        self._initialized = True
        self.awaiting_message_emitter.connect(self.awaiting_message)
        self.print_message_emitter.connect(self.print_message)
        
    def awaiting(self, text: str, label: QLabel, success: bool):
        self.awaiting_message_emitter.emit(text, label, success)
        
    def print(self, device_id: str, text: str, label: QLabel, success:bool = False):
        self.print_message_emitter.emit(device_id, text, label, success)

    def awaiting_message(self, text: str, label: QLabel, success: bool):
            message = text
            if success:
                    label.setStyleSheet(u"QLabel {background-color: #00B333; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                    label.setText(message)
            else:
                    label.setStyleSheet(u"QLabel {background-color: #DE3333;; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                    label.setText(message)

    def print_message(self, device_id: str, text: str, label: QLabel, success:bool):
            message = f"Device ID: {device_id}\n Mensagem:\n"
            message = message + text
            if success:
                    label.setStyleSheet(u"QLabel {background-color: #00B333; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                    label.setText(message)
            else:
                    label.setStyleSheet(u"QLabel {background-color: #DE3333;; padding: 2px; border: 1px solid #c3ccdf; color: rgb(255,255,255); border-radius: 10px}")
                    label.setText(message)
                    
message_emitter = messageEmitter()

class PopupMessageEmitter(QObject):
    _instance = None
    popup_message_emitter = Signal(str, object, str)
    popup_with_response_emitter = Signal(str, object, str, object)  

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        super().__init__()
        self.popup_message_emitter.connect(self.popup_message)
        self.popup_with_response_emitter.connect(self.popup_with_response)
        self._initialized = True

    def send(self, device_id: str, parent, text: str):
        self.popup_message_emitter.emit(device_id, parent, text)

    def popup_with_response_handler(self, device_id: None, parent, text: str, on_response=None):
        self.popup_with_response_emitter.emit(device_id, parent, text, on_response)

    def popup_message(self, device_id: None, parent, text: str):
        if device_id is not None:
            message = f"Device ID: {device_id}\n Mensagem:\n{text}"
        else:
            message = text

        mb = QMessageBox(parent)
        mb.setIcon(QMessageBox.Information)
        mb.setWindowTitle("Alerta")
        mb.setText(message)
        mb.setDefaultButton(QMessageBox.Ok)
        mb.open()

    def popup_with_response(self, device_id: None, parent, text: str, on_response=None):
        """
        Show a message box with Ok/Cancel buttons. Calls on_response(result) when pressed.
        result: True for Ok, False for Cancel
        """
        if device_id is not None:
            message = f"Device ID: {device_id}\n Mensagem:\n{text}"
        else:
            message = text

        mb = QMessageBox(parent)
        mb.setIcon(QMessageBox.Information)
        mb.setWindowTitle("Alerta")
        mb.setText(message)
        mb.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
        mb.setDefaultButton(QMessageBox.Ok)
        mb.button(QMessageBox.Ok).setText("Sim")
        mb.button(QMessageBox.Cancel).setText("Não")

        def handle_response(button):
            if on_response:
                if mb.standardButton(button) == QMessageBox.Ok:
                    on_response(True)
                else:
                    on_response(False)

        mb.buttonClicked.connect(handle_response)
        mb.open()

popup_message_emitter = PopupMessageEmitter()