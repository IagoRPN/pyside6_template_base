import requests
import datetime
from gl_server_http_api.login_functions import *
from gl_server_http_api.manufacture_device_register import *
from gl_server_http_api.customer_functions import *
from gl_serial_api.serial_functions import *

DEBUG= False

BASE_URL = "https://grouplink-api.apidatasafe.com"


class GLClient:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Initialize only once
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, base_url: str = BASE_URL, timeout: int = 10):
        if getattr(self, '_initialized', False):
            return
        self._initialized = True
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "Python-requests/3.13.7"
        })
        self.login_time = 0
        self.impersonate_time = 0
        self.token = None
        self.impersonate_token = 0
        self.role = None
        self.email = None

        self.access_token = {
            "token": "",
            "time": "",
            "ttl": 0
        }
        self.impersonate_token = {
            "token": "",
            "time": "",
        }

    def login(self, email: str, password: str, ttl: int = 28800):
        self.email = email
        url = f"{self.base_url}/login"
        payload = {
            "email": email,
            "password": password,
            "passcode": "001231",
            "ttl": ttl
        }

        try:
            resp = self.session.post(url, json=payload, timeout=self.timeout)
            if resp.status_code == 200:
                data = resp.json()
                self.login_time = datetime.datetime.now()
                self.access_token = {
                    "token": data.get("access_token"),
                    "time": self.login_time,
                    "ttl": ttl
                }

                if not self.access_token.get("token"):
                    self.login_status = False
                    print(data)
                    raise ValueError("Login failed: No access token")

                self.session.headers["Authorization"] = f"Bearer {self.access_token.get('token')}"
                print(f"Logged at {self.access_token.get('time')}")
                print(f"Token: {self.access_token.get('token')}")
                self.login_status = True
                return 0
            elif resp.status_code == 400:
                return -1
            else:
                print(resp.json())
        except Exception as e:
            print(e)
            return -2

    def impersonate(self, user_id: int = None, email: str = None, timeout: int = 10):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "accept": "application/json",
                "Content-Type": "application/json",
                "User-Agent": "Python-requests/3.13.7",
                "Authorization": f"Bearer {self.get_access_value().get('token')}"
            }
        )

        url = f"{BASE_URL}/customer-impersonation"

        if user_id is not None:
            payload = {
                "customer_id": user_id
            }

        resp = self.session.post(url, json=payload, timeout=self.timeout)
        data = resp.json()

        if DEBUG:
            print(data.get("access_token"))
            print(payload)

        if resp.status_code == 201:
            self.impersonate_time = datetime.datetime.now()
            print(f"GLCLient.impersonate: Logged at {self.impersonate_time}")
            self.impersonate_token = {
                "token": data.get("access_token"),
                "time": self.impersonate_time
            }
            return True
        else:
            print(data)

    def get_role(self):
        pass

    def get_access_value(self):
        return self.access_token

    def get_impersonate_value(self):
        return self.impersonate_token

    def get_current_org_id(self, email: str):
        url = f"{BASE_URL}/my-account"
        resp = self.session.get(url, timeout=self.timeout)
        print("get_current_org_id response:", resp.status_code, resp.text)
        if resp.status_code == 200:
            data = resp.json()
            # Try to get org_id from common locations
            # Usage example:
            org_id = self.parse_org_id_from_session(data.get("session", {}))
            print("Org ID:", org_id)
            if org_id is None:
                # Sometimes org_id is nested
                org_id = data.get("customer", {}).get("org_id")
            return org_id
        return None
    
    def parse_org_id_from_session(self, session_dict):
    # Try to get org id from session['org']['id']
        org = session_dict.get("org")
        if org and isinstance(org, dict):
            org_id = org.get("id")
            if isinstance(org_id, int):
                return org_id
        return None
    

login_functions = GLClient()    

def ping(url: str = "https://google.com"):
    try:
        result = requests.get(url)
        if result.status_code == 200:
            return 1
        else:
            return 2
    except Exception as e:
            print(e)
            return 0
