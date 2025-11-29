import requests
import datetime
import json

BASE_URL = "https://grouplink-api.apidatasafe.com"
ENDPOINT_URL = "/manufacture-device-register"
DEBUG = False


class GLManufactureDeviceRegisterHandler:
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
        self.test_parameters_data_raw = {}
        
    def post(self, json_data):
        url = f"{self.base_url}{self.endpoint_url}"
        try:
            resp = self.session.post(url, json=json_data, timeout=self.timeout)
            if resp.status_code == 200 or resp.status_code == 201:
                data = resp.json()
                return data.get("id")
            else:
                return None
        except Exception:
            return None

    def publish(self, external_reference: str, jiga_id_reference: int):
        url = f"{self.base_url}{self.endpoint_url}/publish"
        payload = {
            "external_reference": str(external_reference),
            "jiga_id_reference": int(jiga_id_reference)
        }
        try:
            resp = self.session.post(url, json=payload, timeout=self.timeout)
            if resp.status_code == 200 or resp.status_code == 201 or resp.status_code == 204:
                return resp
            else:
                return None
        except Exception:
           return None

    def inc_print_counter(self, device: int, test_time: int):
        url = f"{self.base_url}{self.endpoint_url}/inc-print-counter"
        payload = {
            "device_id": int(device),
            "print_step": 1,
            "package_is_ready": False,
            "test_time": int(test_time)
        }
        try:
            # Send as a JSON object, not a string
            resp = self.session.post(url, json=payload, timeout=self.timeout)
            if resp.status_code in (200, 201, 204):
                print(resp.json())
                data = resp.json().get("print_counter")
                return data
            else:
                return None
        except Exception:
            return None

    def get(self, created_by: int = None, external_reference: str = None, device_id: int = None, ipp: int = 25, next_page_token: str = None,
                 jiga_id_reference: str = None, mac_address_sta: str = None, mac_address_eth: str = None):

        created_by_url = ""
        external_reference_url = ""
        device_id_url = ""
        next_page_token_url = ""
        jiga_id_reference_url = ""
        mac_address_sta_url = ""
        mac_address_eth_url = ""

        if created_by != None:
            created_by_url = f"created_by={created_by}"

        if external_reference != None:
            external_reference_url = f"external_reference_url={external_reference}"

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

        url = f"{self.base_url}{self.endpoint_url}?{created_by_url}&{device_id_url}&{next_page_token_url}&{external_reference_url}&{jiga_id_reference_url}&{mac_address_sta_url}&{mac_address_eth_url}&ipp={ipp}"

        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json()
            return data
        else:
            return r.json()
        
    def get_value(self, created_by: int = None, external_reference: str = None, device_id: int = None, ipp: int = 25, next_page_token: str = None, 
                 jiga_id_reference: str = None, mac_address_sta: str = None, mac_address_eth: str = None, value: str = None):
        
        created_by_url = ""
        external_reference_url = ""
        device_id_url = ""
        next_page_token_url = ""
        jiga_id_reference_url = ""
        mac_address_sta_url = ""
        mac_address_eth_url = ""

        if created_by != None:
            created_by_url = f"created_by={created_by}"

        if external_reference != None:
            external_reference_url = f"external_reference_url={external_reference}"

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

        url = f"{self.base_url}{self.endpoint_url}?{created_by_url}&{device_id_url}&{next_page_token_url}&{external_reference_url}&{jiga_id_reference_url}&{mac_address_sta_url}&{mac_address_eth_url}&ipp={ipp}"

        if DEBUG:
            print(url)
        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json()
            return data.get("rows")[0].get(value)
        else:
            return r.json()

    def getOrgId(self, device_id: int):
        org_id = self.get_value(device_id=device_id, value="org_id")
        return org_id

    def readDeviceFlags(self, device_id: int, org_id: int):
        url = f"{self.base_url}{self.endpoint_url}/read-all-device-flags?device_id={device_id}&org_id={org_id}"

        resp = self.session.get(url, timeout=self.timeout)
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            raise
    
        return resp

    def updateDeviceFlags(self, device_id: int, org_id: int, **flags):
        url = f"{self.base_url}{self.endpoint_url}/update-device-flags"

        flags_list = []
        for flag_name, status in flags.items():
            flags_list.append({"flag": flag_name, "status": status})

        payload = {
            "device_id": device_id,
            "org_id": org_id,
            "flags": flags_list
        }
        print("Payload:", payload)

        resp = self.session.patch(url, json=payload, timeout=self.timeout)
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            raise
    
        return resp
    
    def createDeviceFlagsAsFalse(self, device_id: int, org_id: int, flags: list):
        if not isinstance(device_id, int) or not isinstance(org_id, int):
            print("Error: device_id or org_id is not an integer!", device_id, org_id)
            return None
        if not flags or not all(isinstance(f, str) for f in flags):
            print("Error: flags list is empty or contains non-string elements!", flags)
            return None

        url = f"{self.base_url}{self.endpoint_url}/update-device-flags"
        flags_list = [{"flag": flag_name, "status": False} for flag_name in flags]
        payload = {
            "device_id": device_id,
            "org_id": org_id,
            "flags": flags_list
        }
        print("Payload:", payload)

        resp = self.session.patch(url, json=payload, timeout=self.timeout)
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            print("Response text:", resp.text)
            raise

        return resp
    
    
    def getDraftStatus(self, device_id):
        draft_status = self.get_value(device_id=device_id, value="is_draft")
        return draft_status
    
    def setPackageIsReadyTrue(self, device: int):
        url = f"{self.base_url}{self.endpoint_url}/inc-print-counter"
        payload = {
            "device_id":int(device),
            "print_step":256,
            "package_is_ready":True
        }
        try:
            resp = self.session.post(url, json=payload, timeout=self.timeout)
            print(payload)

            
            return resp

        except Exception as e:
            print(f"HTTP error: {e}")
            raise

    def readTestParameters(self):
        url = f"{self.base_url}/sdk/device-hw-check-logged"

        self.session.headers.update (
            {
            "accept":"application/json",
            "Authorization": f"Bearer {self.token}"
            }
        )

        try:
            resp = self.session.get(url, timeout=self.timeout)
            try:
                resp.raise_for_status()
            except requests.exceptions.HTTPError as e:
                if resp.status_code == 401:
                    print("[ERROR] Unauthorized: Check your token or login credentials.")
                else:
                    print(f"[ERROR] HTTP error: {e}")
                return None
            self.test_parameters_data_raw = json.loads(resp.text).get("data")
            return resp
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            raise
      
    def get_raw_data(self):
        return self.test_parameters_data_raw

    def readSingleDeviceWhitelabel(self, device_id: int):
        url = f"{self.base_url}/{self.endpoint_url}/wldt/device-whitelabels?device_id={device_id}"

        resp = self.session.get(url, timeout=self.timeout)
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            raise
        
        return resp.text    
    
    def readMultipleDevicesWhitelabel(self, device_ids: list[int]):
        ids_query = '&'.join([f"device_ids={id}" for id in device_ids])
        url = f"{self.base_url}{self.endpoint_url}/wldt/multiple-devices-whitelabels?{ids_query}"

        resp = self.session.get(url, timeout=self.timeout)
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            print(f"HTTP error: {e}")
            raise
        return resp.text

manufacture_device_register = GLManufactureDeviceRegisterHandler()
