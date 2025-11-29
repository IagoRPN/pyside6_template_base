import json
import threading
from gl_server_http_api.login_functions import *
from gl_server_http_api.manufacture_device_register import *
from gl_server_http_api.device_register_functions import *
from datetime import datetime, timedelta
from app.security import *
from app.qt_core import *
from app.app_functions import *
from app.error_handler import *
from PySide6.QtCore import Signal, QObject
from app.messageHandler import *
import traceback

class LabelUpdateEmitter(QObject):
    update_label = Signal(str)

class MenuUpdateEmitter(QObject):
    update_menu = Signal(dict)

class LoginManager(QObject):
    _instance = None
    label_emitter = LabelUpdateEmitter()
    menu_emitter = MenuUpdateEmitter()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self._initialized = True

        self.login_status = False
        self.test_parameters_raw = None
        self.timer_thread_ref = None
        self.ui = None

        self.filename = "application\\config.json"

        self.login_dict = {
            "user": "",
            "password": "",
            "token": "",
            "last_login_time": "",
            "ttl": 0,
            "model_raw": "",
            "model": "",
            "partnumber": "",
            "org_id":0
        }
        
    def setup(self, parent):
        self.parent = parent
        self.ui = parent.ui

        # self.btLogin = self.ui.cardLogin.btLogin
        # self.lineEditUser = self.ui.cardLogin.lineEditUser
        # self.lineEditPassword = self.ui.cardLogin.lineEditPassword

        # self.btLogin.clicked.connect(self.handle_login_threaded)
        # self.lineEditPassword.returnPressed.connect(self.handle_login_threaded)

        self.models_menu = self.ui.menuConfig.addMenu("Models")

        # TODO Used for debug, remove later
        # self.ui.wifiStatus.clicked.connect(self.login_debug_handler)

        self.label_emitter.update_label.connect(self.update_label)
        self.menu_emitter.update_menu.connect(self.update_model_menu)
        
        self.debug_message = app_functions_emitter.debug

        self.popup = popup_message_emitter.send

        setup_security()
        self.read_from_config_json()

        try:
            self.test_parameters_raw = json.loads(read_test_parameters_json(self.ui))
        except Exception as e:
            self.test_parameters_raw = {}
            self.debug_message(str(e), None)

        if isinstance(self.test_parameters_raw, str):
            test_parameters_json = json.loads(self.test_parameters_raw)
        else:
            test_parameters_json = self.test_parameters_raw

        models = ""
        config_id = 0
        if isinstance(test_parameters_json, dict):
            if "data" in test_parameters_json and isinstance(test_parameters_json["data"], dict):
                models = test_parameters_json["data"].get("models", "")
                config_id = test_parameters_json.get("id", 0)
            else:
                # fallback: maybe the dict itself is the data
                models = test_parameters_json.get("models", "")
                config_id = test_parameters_json.get("id", 0)
        test_parameter_manager.set(models, config_id)

    def login_debug_handler(self):
        for k, v in self.login_dict.items():
            print(f"  {k}: {v}")

        test_parameter_manager.set_version()
        id_value = test_parameter_manager.get_config_id()
        status = test_parameter_manager.get_status()
        version = test_parameter_manager.get_version()
        parameters = test_parameter_manager.get_parameters()
        flags = test_parameter_manager.get_flags()
        parameters_menu = test_parameter_manager.get_parameters_menu_dict()

        self.debug_message(f"ID: {id_value}", None)
        self.debug_message(f"Status: {status}", None)
        self.debug_message(f"Version: ", None)
        # Support both dict and list of tuples for version
        if isinstance(version, dict):
            items = version.items()
        else:
            items = version
        for k, v in items:
            self.debug_message(f"  {k}: {v}", None)
        self.debug_message(f"Parameters: {parameters}", None)
        self.debug_message(f"Flags: {flags}", None)
        self.debug_message(f"Parameters Menu: {parameters_menu}", None)


    def handle_login_threaded(self):
        def worker():
            self.handle_login()
        threading.Thread(target=worker, daemon=True, name="login_handler").start()

    def update_label(self, text):
        self.ui.labelSelectedModel.setText(text)

    def handle_login(self):
        if not ping():
            # Emit signal to show message box in main thread
            self.popup("", self.parent, "Sem conexão com a internet")
            return

        try:
            if (self.lineEditUser.text() == self.login_dict["user"]) & (self.lineEditPassword.text() == self.login_dict["password"]) &  (self.isTokenReusable()):
                self.debug_message("Token reutilizavel", None)
                response = True
            else:
                self.debug_message("Token não reutilizavel", None)
                model = self.login_dict.get("model")
                model_raw = self.login_dict.get("model_raw", "")
                part_number = self.login_dict.get("partnumber", "")

                response = self.login_function()
                if response:
                    self.login_dict = {
                        "user":self.lineEditUser.text(),
                        "password":self.lineEditPassword.text(),
                        "token":login_functions.get_access_value().get("token"),
                        "last_login_time":login_functions.get_access_value().get("time"),
                        "ttl":login_functions.get_access_value().get("ttl"),
                        "org_id":login_functions.get_current_org_id(email=self.lineEditUser.text()),
                        "model": model,
                        "model_raw": model_raw,
                        "partnumber": part_number
                    }
                    self.save_to_config_json()
        except Exception as e:
            self.debug_message(str(e), None)
            self.debug_message(traceback.format_exc(), None)
            response = self.login_function()

        manufacture_device_register.setup(token=login_manager.login_dict.get("token"))
        device_register.setup(token=login_manager.login_dict.get("token"))

        try:
            if response:
                test_parameter_manager.test_parameter_handler(self.ui)

                try:
                    self.test_parameters_raw = json.loads(read_test_parameters_json(self.ui))
                except Exception as e:
                    self.test_parameters_raw = {}
                    self.debug_message(str(e), None)

                if isinstance(self.test_parameters_raw, str):
                    test_parameters_json = json.loads(self.test_parameters_raw)
                else:
                    test_parameters_json = self.test_parameters_raw

                models = ""
                config_id = 0
                if isinstance(test_parameters_json, dict):
                    if "data" in test_parameters_json and isinstance(test_parameters_json["data"], dict):
                        models = test_parameters_json["data"].get("models", "")
                        config_id = test_parameters_json.get("id", 0)
                    else:
                        # fallback: maybe the dict itself is the data
                        models = test_parameters_json.get("models", "")
                        config_id = test_parameters_json.get("id", 0)
                test_parameter_manager.set(models, config_id)

                self.lineEditUser.setDisabled(True)
                self.lineEditPassword.setDisabled(True)
                self.btLogin.setDisabled(True)

                updateButtonStyle(self.btLogin, "LOGIN", True)
                self.ui.wifiStatus.setDisabled(False)
                self.login_status = True

                self.menu_emitter.update_menu.emit({})
            else:
                self.lineEditUser.setDisabled(False)
                self.lineEditPassword.setDisabled(False)
                self.btLogin.setDisabled(False)
                updateButtonStyle(self.btLogin, "LOGIN", False)
                self.ui.wifiStatus.setDisabled(True)
                self.login_status = False
        except Exception as e:
            self.debug_message("Section Functions: " + str(e), None)
            self.debug_message(traceback.format_exc(), None)

    def login_function(self):
        user = self.lineEditUser.text()
        password = self.lineEditPassword.text()
        
        if user is not None and password is not None and str(user).strip() != "" and str(password).strip() != "":
            login_status = login_functions.login(user, password)
            self.debug_message(login_status, None)
            if  login_status == 0:
                return True
            
            elif login_status == -1:
                self.popup(None, self.parent, "Usuário ou senha inválidos.")
                return False
        return False

    def getLoginStatus(self):
        return self.login_status    

    def save_to_config_json(self):
        try:
            app_folder = local_path()
            with open(os.path.join(app_folder, self.filename), "wb") as f:
                data = encrypt_data(json.dumps(self.login_dict, ensure_ascii=False, default=str))
                f.write(data)
            print("Encrypted login data saved successfully.")
        except Exception as e:
            self.debug_message(str(e), None)

    def read_from_config_json(self):
        import traceback
        try:
            app_folder = local_path()
            with open(os.path.join(app_folder, self.filename), "rb") as f:
                data = json.loads(decrypt_data(f.read()))
            
            print("Data: ", data)
            self.login_dict = data

            self.lineEditUser.setText(self.login_dict.get("user"))
            self.lineEditPassword.setText(self.login_dict.get("password"))
        except Exception as e:
            self.debug_message(str(e), None)
            self.debug_message(traceback.format_exc(), None)

    def isTokenReusable(self):
        last_login_time_str = self.login_dict.get("last_login_time")
        ttl = self.login_dict.get("ttl")
        if not last_login_time_str or not ttl:
            return False
        try:
            last_login_time = datetime.fromisoformat(last_login_time_str)
        except Exception:
            return False
        last_login_day = last_login_time.day
        current_time = datetime.now()
        current_time_day = current_time.day
        diff_time = current_time - last_login_time
        try:
            token_timeout = timedelta(seconds=int(ttl))
        except Exception:
            return False

        if (diff_time < token_timeout) and (last_login_day == current_time_day):
            return True
        else:
            return False
        
    def update_model_menu(self):
        # Use filtered model/part_number dict from TestParameterManager
        self.models_menu.clear()
        menu_dict = test_parameter_manager.get_parameters_menu_dict()
        stored_part_number = login_manager.login_dict.get("partnumber", "")
        first_checkable_action = None
        checked_action_set = False
        for model_name, part_numbers in menu_dict.items():
            model_name_upper = model_name.upper().removeprefix("GL-").removeprefix("GL")
            model_name_upper = f"GL-{model_name_upper}"
            model_menu = self.models_menu.addMenu(model_name_upper)
            for part_number in part_numbers:
                action = QAction(part_number, model_menu)
                action.setCheckable(True)
                # Check if this action should be checked (saved in login_dict)
                if not checked_action_set and part_number == stored_part_number:
                    action.setChecked(True)
                    checked_action_set = True
                model_menu.addAction(action)
                action.triggered.connect(lambda checked, a=action: self.on_part_number_checked(a, checked))
                if first_checkable_action is None:
                    first_checkable_action = action
        # If no action was checked from login_dict, check the first checkable action
        if not checked_action_set and first_checkable_action is not None:
            first_checkable_action.setChecked(True)
        # Ensure login_dict is always valid and matches the current active menu
        self.update_partnumber_dict()
                    
    def on_part_number_checked(self, action, checked):
        # Only allow checking, not unchecking by click
        if not checked:
            # Block unchecking by click, immediately re-check
            action.blockSignals(True)
            action.setChecked(True)
            action.blockSignals(False)
            return

        # Uncheck all other actions first
        for model_action in self.models_menu.actions():
            model_menu = model_action.menu()
            if model_menu:
                for act in model_menu.actions():
                    if act.isCheckable() and act is not action:
                        act.blockSignals(True)
                        act.setChecked(False)
                        act.blockSignals(False)

        action._was_checked = True
        self.update_partnumber_dict(action)

    def update_partnumber_dict(self, triggering_action=None):
        part_number = None
        model_name = None
        # Prefer the triggering_action if provided and checked
        if triggering_action is not None and triggering_action.isChecked():
            for model_action in self.models_menu.actions():
                model_menu = model_action.menu()
                if model_menu and triggering_action in model_menu.actions():
                    part_number = triggering_action.text()
                    model_name = model_menu.title()
                    break
        else:
            # Find the first checked action in all model menus
            for model_action in self.models_menu.actions():
                model_menu = model_action.menu()
                if model_menu:
                    for act in model_menu.actions():
                        if act.isCheckable() and act.isChecked():
                            part_number = act.text()
                            model_name = model_menu.title()
                            break
                if part_number and model_name:
                    break
        if model_name:
            login_manager.login_dict["model_raw"] = model_name.lower().replace("-", "")
            login_manager.login_dict["model"] = model_name
            login_manager.login_dict["partnumber"] = part_number or ""

        print(f"Updated part number: {login_manager.login_dict['partnumber']}, Model: {login_manager.login_dict['model']}")
        login_manager.update_label(f"Model: {login_manager.login_dict['model']} | Part Number: {login_manager.login_dict['partnumber']}")
        login_manager.save_to_config_json()

# Singleton instance
login_manager = LoginManager()

class TestParameterManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.filename = "application\\parameters.json"

        self.parameters_dict = {
            "models": "",
            "id": 0
        }

        self.version_dict = {
            "part_number": "",
            "firmware": "",
            "firmware_test": "",
            "bootloader": "",
            "firmware_version": "",
            "firmware_test_version": "",
            "jig_version": "",
            "functional_test": bool(False),
            "flags": []
        }
        
        self.jig_dict = {
            "jig_id_reference": None,
            "jig_version": None,
            "commander_version": None,
            "jlink_version": None,
            "serial_numbers": [None]
        }


    def test_parameter_handler(self, ui):
        resp = manufacture_device_register.readTestParameters()
        if resp is None:
            print("Failed to fetch test parameters (response is None).")
            self.debug_message("Erro ao buscar parâmetros de teste do servidor.", None)
            return None

        try:
            resp_json = json.loads(resp.text)
        except Exception as e:
            print(f"Failed to parse test parameters response: {e}")
            self.debug_message(f"Erro ao processar resposta dos parâmetros de teste: {e}", None)
            return None

        if resp_json.get("id") != self.get_config_id():
            self.set(resp_json["data"].get("models", ""), resp_json["data"].get("id", 0))
            save_test_parameters_json(ui, json.dumps(resp_json, ensure_ascii=False, default=str))

        test_parameter = self.parameters_dict.get("models", {})
        if not test_parameter:
            print("No model data available.")
            return None

        return test_parameter

    def set(self, models, id):
        self.parameters_dict = {
            "models": models,
            "id": id
        }

    def get(self, key=None):
        if key is None:
            return self.parameters_dict
        return self.parameters_dict.get(key)


    def set_version(self, model_key=None, part_number_key=None):
        if model_key is None:
            model_key = login_manager.login_dict.get("model_raw")
        if part_number_key is None:
            part_number_key = login_manager.login_dict.get("partnumber")

        if "models" in self.parameters_dict and model_key in self.parameters_dict["models"]:
            model_info = self.parameters_dict["models"][model_key]
            for version in model_info.get('version', []):
                if version.get('part_number') == part_number_key:
                    self.version_dict = version
                    return True
        return False    
    
    def get_version(self):
        return self.version_dict
    
    def get_config_id(self):
        return self.parameters_dict.get("id", 0)

    def get_models(self):
        return self.parameters_dict.get("models", {})

    def _find_model_info(self, model_key):
        models = self.parameters_dict.get("models", {})
        if not isinstance(models, dict):
            return None
        normalized_key = model_key.strip().lower().replace('-', '')
        for k, v in models.items():
            if k.strip().lower().replace('-', '') == normalized_key:
                return v
        return None

    def get_status(self, model_key=None):
        if model_key is None:
            model_key = login_manager.login_dict.get("model_raw")
        model_info = self._find_model_info(model_key)
        if model_info:
            return model_info.get('status', "")
        return ""
    
    def get_parameters(self, model_key=None):
        if model_key is None:
            model_key = login_manager.login_dict.get("model_raw")

        model_info = self._find_model_info(model_key)
        if model_info:
            # Exclude 'version' and 'status' keys
            return {kk: vv for kk, vv in model_info.items() if kk not in ("version", "status")}
        return {}
    
    def get_firmware_release(self):
        self.set_version()
        return self.version_dict.get("firmware", "")

    def get_firmware_test(self):
        self.set_version()
        return self.version_dict.get("firmware_test", "")
    
    def get_release_version(self):
        self.set_version()
        return self.version_dict.get("firmware_version", "")
    
    def get_bootloader(self):
        self.set_version()
        return self.version_dict.get("bootloader", "")

    def get_model(self, key=None):
        if key is None:
            return self.parameters_dict
        return self.parameters_dict["models"].get(key)
    
    def get_config_id(self):
        return self.parameters_dict.get("id", 0)
    
    def get_version_list(self, model_key=None):
        if model_key is None:
            model_key = login_manager.login_dict.get("model_raw")

        if "models" in self.parameters_dict and model_key in self.parameters_dict["models"]:
            model_info = self.parameters_dict["models"][model_key]
            return model_info.get('version', [])
        return []
   
    def get_flags(self):
        self.set_version()
        print("Getting flags from version_dict:", self.version_dict.get('flags', []))
        return self.version_dict.get('flags', [])
    
    def get_parameters_menu_dict(self):
        org_id_filter = login_manager.login_dict.get("org_id", 0)
        models = self.parameters_dict.get("models", {})
        if not isinstance(models, dict):
            return {}
        result = {}
        for model_name, model_info in models.items():
            # TODO Change org_id_filter to admin permission check
            # If org_id == 1, include all models. Otherwise, only include if status == 'active'.
            if org_id_filter != 1 and model_info.get('status', '').lower() != 'active':
                continue
            part_numbers = []
            for version in model_info.get('version', []):
                pn = version.get('part_number')
                if pn:
                    part_numbers.append(pn)
            model_name_upper = model_name.upper().removeprefix("GL-").removeprefix("GL")
            model_name_upper = f"GL-{model_name_upper}"
            result[model_name_upper] = part_numbers
        return result   

test_parameter_manager = TestParameterManager()

