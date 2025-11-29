import requests

BASE_URL = "https://grouplink-api.apidatasafe.com"
ENDPOINT_URL = "/customer"

class Customer:
    def __init__(self, token: str = "", base_url: str = BASE_URL, endpoint_url = ENDPOINT_URL, timeout: int = 10):
        self.base_url = base_url
        self.endpoint_url = endpoint_url
        self.token = token
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
            "accept":"application/json",
            "Content-Type":"application/json",
            "User-Agent": "Python-requests/3.13.7",
            "Authorization": f"Bearer {self.token}"
            }
        )
        self.login_time = 0

    def get(self, org_id: int = None,  ipp: int = 25, next_page_token: str = None, email: str = None):

        org_id_url = ""
        email_url = ""
        next_page_token_url = ""

        if org_id != None:
            org_id_url = f"org_id={org_id}"

        if email != None:
            email_url = f"email={email}"

        if next_page_token != None:
            next_page_token_url = f"next_page_token={next_page_token}"

        url = f"{self.base_url}{self.endpoint_url}?{org_id_url}&{email_url}&{next_page_token_url}&ipp={ipp}"
        
        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json()
            return data
        else:
            return r.json()

    def get_value(self, org_id: int = None,  ipp: int = 25, next_page_token: str = None, email: str = None, value: str = None):

        org_id_url = ""
        email_url = ""
        next_page_token_url = ""

        if org_id != None:
            org_id_url = f"org_id={org_id}"

        if email != None:
            email_url = f"email={email}"

        if next_page_token != None:
            next_page_token_url = f"next_page_token={next_page_token}"

        url = f"{self.base_url}{self.endpoint_url}?{org_id_url}&{email_url}&{next_page_token_url}&ipp={ipp}"
        
        r = self.session.get(url)
        if r.status_code == 200:
            data = r.json().get("rows")[0].get(value)
            return data
        else:
            return r.json()
        
    

    def post(self, payload: dict):
        pass

    