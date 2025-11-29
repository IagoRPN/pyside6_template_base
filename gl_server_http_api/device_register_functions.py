import requests
import datetime

BASE_URL = "https://grouplink-api.apidatasafe.com"
ENDPOINT_URL = "/device-register"

DEBUG = False

class GLDeviceRegisterHandler:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, '_initialized', False):
            return
        self._initialized = True
        self.base_url = BASE_URL
        self.endpoint_url = ENDPOINT_URL
    
    def setup(self, token: str = "", timeout: int = 10):
        self.token = token
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update (
            {
            "accept":"application/json",
            "Content-Type":"application/json",
            "User-Agent": "Python-requests/3.13.7",
            "Authorization": f"Bearer {self.token}"
            }
        )
        self.login_time = 0

    def get(self, org_id: int = None, device_id: int = None, ipp: int = 25, next_page_token: str = None, 
                 jiga_id_reference: str = None, mac_address_sta: str = None, mac_address_eth: str = None):

        org_id_url = ""
        device_id_url = ""
        next_page_token_url = ""
        jiga_id_reference_url = ""
        mac_address_sta_url = ""
        mac_address_eth_url = ""

        if org_id != None:
            org_id_url = f"org_id={org_id}"
            
        if device_id != None:
            device_id_url = f"device_id={device_id}"
            
        if next_page_token != None:
            next_page_token_url = f"next_page_token={next_page_token}"

        if jiga_id_reference != None:
            jiga_id_reference_url = f"jiga_id_reference={jiga_id_reference}"

        if mac_address_sta != None:
            mac_address_sta_url = f"mac_address_sta={mac_address_sta}"

        if mac_address_eth != None:
            mac_address_eth_url = f"mac_address_eth={mac_address_eth}"

        url = f"{self.base_url}{self.endpoint_url}?{org_id_url}&{device_id_url}&{next_page_token_url}&{jiga_id_reference_url}&{mac_address_sta_url}&{mac_address_eth_url}&ipp={ipp}"
        if DEBUG:
            print(url)
        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json()
            return data
        else:
            return r.json()
        
    def get_value(self, org_id: int = None, device_id: int = None, ipp: int = 25, next_page_token: str = None, 
                 jiga_id_reference: str = None, mac_address_sta: str = None, mac_address_eth: str = None, value: str = None):
        
        org_id_url = ""
        device_id_url = ""
        next_page_token_url = ""
        jiga_id_reference_url = ""
        mac_address_sta_url = ""
        mac_address_eth_url = ""

        if org_id != None:
            org_id_url = f"org_id={org_id}"

        if device_id != None:
            device_id_url = f"device_id={device_id}"
            
        if next_page_token != None:
            next_page_token_url = f"next_page_token={next_page_token}"

        if jiga_id_reference != None:
            jiga_id_reference_url = f"jiga_id_reference={jiga_id_reference}"

        if mac_address_sta != None:
            mac_address_sta_url = f"mac_address_sta={mac_address_sta}"

        if mac_address_eth != None:
            mac_address_eth_url = f"mac_address_eth={mac_address_eth}"

        url = f"{self.base_url}{self.endpoint_url}?{org_id_url}&{device_id_url}&{next_page_token_url}&{jiga_id_reference_url}&{mac_address_sta_url}&{mac_address_eth_url}&ipp={ipp}"
        
        if DEBUG:
            print(url)
        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json()
            return data.get("rows")[0].get(value)
        else:
            return r.json()

    def post(self, payload: dict):

        r = self.session.post(url = f"{self.base_url}{self.endpoint_url}", json=payload, timeout=self.timeout)
        r.raise_for_status()

        if r.status_code() == 200:
            resp_id = r.json()
            return resp_id
        else:
            r.json()
            return r.json()
        
device_register = GLDeviceRegisterHandler()

