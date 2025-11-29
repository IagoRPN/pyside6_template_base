import traceback
from app.qt_core import *
from time import sleep

class jigFunctions(QObject):
    _instance = None
    update_card_emitter = Signal(object, str, str)

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        super().__init__()
        self.update_card_emitter.connect(self.update_card_handler)
        self._initialized = True

    def update_card(self, card, data, test_status):
        self.update_card_emitter.emit(card, data, test_status)

    def update_card_handler(self, card, data, test_status):
        if card is None:
            return
        
        styles = {
            "PASS": "font-size: 12px; font-weight: bold; background-color: green;border-radius: 10px;border: 1px solid black;color: rgb(255,255,255);",
            "FAIL": "font-size: 12px; font-weight: bold; background-color: red;border-radius: 10px;border: 1px solid black;color: rgb(255,255,255);",
            "TESTING": "font-size: 12px; font-weight: bold; background-color: orange;border-radius: 10px;border: 1px solid black;color: rgb(0,0,0);",
            "AWAITING": "font-size: 12px; font-weight: bold; background-color: rgb(200,230,10);border-radius: 10px;border: 1px solid black;color: rgb(0,0,0);"
        }
        if isinstance(card, (tuple, list)):
            for c in card:
                d = data if not isinstance(data, (tuple, list)) else data[card.index(c)] if len(data) == len(card) else data[0] if data else ""
                # if test_status == "TESTING":
                #     d = test_status
                c.label_result.setStyleSheet(styles.get(test_status, ""))
                c.label_result.setText(d)
        else:
            d = data
            # if test_status == "TESTING":
            #     d = test_status
            card.label_result.setStyleSheet(styles.get(test_status, ""))
            card.label_result.setText(d)

    def send_data(self, data):
        from app.serialJigFunctions import serial_jig_worker
        serial_jig_worker.send_jig(data)

    def restart_dut(self):
        self.send_data("{\"cmd\":\"power_off\"}\r\n")
        sleep(0.2)
        self.send_data("{\"cmd\":\"power_on\"}\r\n")

    def parameter_validation(self, value, min_value, max_value):
        result = "FAIL"

        if min_value <= value <= max_value:
            result = "PASS"

        return result
    
    def get_last_not_null(self, key, dict):
        """
        Returns the last non-None value from the dut_test_data[key] list, or None if all are None.
        """
        values = dict.get(key, [])
        for v in reversed(values):
            if v is not None:
                return v
        return None
    
    def update_combo_box(self, combo_box, serial_numbers):
        try:
            selected_serial = "89732290"
            if isinstance(serial_numbers, list) and serial_numbers:
                combo_box.clear()
                for sn in serial_numbers:
                    combo_box.addItem(sn)
                # Always mark as selected if present
                if selected_serial in serial_numbers:
                    index = serial_numbers.index(selected_serial)
                    combo_box.setCurrentIndex(index)
        except Exception as e:
            print(f"Error updating combo box: {e}")
            print(traceback.format_exc())
    
jig_functions = jigFunctions()