#python -m gl_server_http_api.main

from .login_functions import *
from .manufacture_device_register import *
from .device_register_functions import *
import json
import os
import sys
import datetime
import time

if __name__ == "__main__":
    while 1:
        user_input = input("Enter a value (or type '0' to exit): ").strip()
        try:
            user_input = int(user_input)
        except ValueError:
            print("Please enter a valid integer or '0' to exit.")
            continue
    
        if user_input == 0:
            print("Exiting by 0 command.")
            sys.exit(0)       

        if user_input == 1:
            '''
            Test the login function and set the token and login time
            '''
            app_folder = os.path.dirname(os.path.abspath(__file__))
            print("App folder:", app_folder)
            with open(os.path.join(app_folder, "data.json"), "r") as f:
                print(f)
                data = json.load(f)
                user = data.get("user")
                password = data.get("password")
            client = GLClient()
            client.login(user, password)
            access_token = login_functions.get_access_value().get("token")
            print(access_token)
            manufacture_device_register.setup(token=access_token)
            
        elif user_input == 2:
            resp = manufacture_device_register.readDeviceFlags(2, 1)
            print("Status code:", resp.status_code)
            print("Response content:", resp.text)
            print("Json: ", resp.json())
        
            print("Device Id:", resp.json()["device_id"])
            print("Org Id:", resp.json()["org_id"])
            print("Flag: " + resp.json()["flags"][0]["flag"] + " | Status: " + str(resp.json()["flags"][0]["status"]))
            
            for flag in resp.json()["flags"]:
                print(f"  Flag: {flag['flag']}, Status: {flag['status']}, Updated by: {flag['updated_by']}")

        elif user_input == 3:
            resp = manufacture_device_register.updateDeviceFlags(2, 1, 
                                              ultrassom_label=True, 
                                              device_id_laser=True)
            print("Status code:", resp.status_code)
            print("Response content:", resp.text)
            print("Json: ", resp.json())
            
        elif user_input == 4:
            resp = manufacture_device_register.readTestParameters()
            print("Status code:", resp.status_code)

            data = json.loads(resp.text)
            models = data["data"]["models"]
            
            for model_name, model_info in models.items():
                # print(f"Model: {model_name}, Status: {model_info['status']}")
                # To access versions:
                for version in model_info.get("version", []):
                    print(f"  Model: {model_name}, Part Number: {version['part_number']}, Firmware: {version['firmware']}")

        elif user_input == 5:
            print("Tests impersonate function")
            client.impersonate(user_id=449)
            impersonate_token = Token.get_impersonate_value().get("token")
            print(f"Impersonate token: {impersonate_token}")

        elif user_input == 6:
            print("Tests manufacture device register get function")
            manufacture_device_id_reg = manufacture_device_register.get(device_id=3617982944)
            print(manufacture_device_id_reg)

        elif user_input == 7:
            print("***Tests device register get function***")
            device_id_reg = device_register.get(device_id=3617982944)
            print(device_id_reg)

        elif user_input == 8:
            '''
            Tests device register get value function
            '''
            device_id_reg = device_register.get_value(device_id=3617982944, value="model")
            print(device_id_reg)

        elif user_input == 9:
            current_time = datetime.datetime.now()
            last_login_time = login_functions.get_access_value().get("time")
            diff = current_time - last_login_time
            print(diff)
            if diff < datetime.timedelta(seconds=10):
                print(True)
            else:
                print(False)

        elif user_input == 10:
            if ping():
                print("internet ok")
            else:
                print("internet nok")

        elif user_input == 11:
            impersonated_token = login_functions.impersonate(user_id="449")
            register_impersonated = manufacture_device_register.get(token=impersonated_token)
            resp = manufacture_device_register.setPackageIsReadyTrue(device=3007683888)
            print(f"{resp.json()}")

        elif user_input == 12:
            # Check for specific whitelabels
            device_id_ = input("Enter a device id: ").strip()

            resp = json.loads(manufacture_device_register.readSingleDeviceWhitelabel(device_id=device_id_))
            # print(f"{resp}")
            device_id = resp['device_id']
            whitelabels = resp['whitelabels']
            count = resp['count']
            last_updated = resp['last_updated']

            import time
            now_ms = int(time.time() * 1000)
            one_hour_ms = 60 * 60 * 1000 * 96

            print("now_ms:", now_ms)
            print("one_hour_ms:", one_hour_ms)

            for entry in whitelabels:
                ts_max = entry['tsmax']
                delta_t = now_ms - ts_max
                # print("delta_t:", delta_t)

                if delta_t <= one_hour_ms:
                    dt_max = datetime.datetime.fromtimestamp(ts_max / 1000)
                    print(f"Whitelabel: {entry['whitelabel']}, tsmax: {dt_max.strftime('%Y-%m-%d %H:%M:%S')}")

            check_whitelabels = ["AD175234C0FF32", "7DFFFF7DFFFF70"]
            filtered_whitelabels = [entry['whitelabel'] for entry in whitelabels if (now_ms - entry['tsmax']) <= one_hour_ms]
            found_labels = [label for label in filtered_whitelabels if label in check_whitelabels]
            print("Found whitelabels in time window:", found_labels)

        elif user_input == 13:
            device_id_list = []
            while True:
                entry = input("Enter a new device id (or type '0' to finish): ").strip()
                if entry == '0':
                    break
                try:
                    device_id = int(entry)
                    device_id_list.append(device_id)
                except ValueError:
                    print("Please enter a valid integer or '0' to finish.")
                    continue

            if device_id_list:
                resp = manufacture_device_register.readMultipleDevicesWhitelabel(device_ids=device_id_list)
                print(f"{resp}")







