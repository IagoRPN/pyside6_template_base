import os
import re
import subprocess
import json
from sys import version
from app.app_functions import app_functions_emitter

# BLE_SERIES_1 = "EFR32BG1P332F256GM32"
# BLE_SERIES_2 = "EFR32BG21A020F512IM32"

class cmdFunctionsBLE:

    def __init__(self, parent=None, chip=None):
        self.parent = parent
        self.ble_chip = chip
        self.debug_message = app_functions_emitter.debug

    def run_prompt_command(self, command):
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            return result.returncode, result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return -1, '', str(e)

    def get_device_info(self):
        output = self.run_prompt_command("commander --version")[1]
        commander_version = None
        m = re.search(r'^Simplicity Commander\s+([\w\d\.-]+)', output, re.MULTILINE)
        if m:
            commander_version = m.group(1)
        jlink_version = None
        m = re.search(r'JLink DLL version:\s*([\w\d\.]+)', output)
        if m:
            jlink_version = m.group(1)
        serial_numbers = re.findall(r'Emulator found with SN=(\d+)', output)
        print({'commander_version': commander_version, 'jlink_version': jlink_version, 'serial_numbers': serial_numbers})
        return {'commander_version': commander_version, 'jlink_version': jlink_version, 'serial_numbers': serial_numbers}

    def get_security_status_ble(self, segger_id):
        cmd = (
            f"commander security status --json --serialno {segger_id} --device {self.ble_chip}"
        )
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"get_security_status_ble: {stdout}", "cmd")
        try:
            parsed = json.loads(stdout)
            sec = parsed.get("security_status", {})
            debug_lock = sec.get("debug_lock")
            serial_number = sec.get("serial_number")
            print("Parsed security status data:", debug_lock, serial_number)
            return debug_lock, serial_number
        except Exception as e:
            print(f"Failed to parse security status JSON: {e}")
            return None, None

    def get_unique_id_ble(self, segger_id):
        cmd = (
            f"commander device info --json --serialno {segger_id} --device {self.ble_chip}"
        )
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"get_unique_id_ble: {stdout}", "cmd")
        try:
            parsed = json.loads(stdout)
            device_info = parsed.get("device_info", {})
            unique_id = device_info.get("unique_id")
            print("Parsed unique ID:", unique_id)
            return unique_id
        except Exception as e:
            print(f"Failed to parse device info JSON: {e}")
            return None

    def lock_flash_ble(self, segger_id, status):
        cmd = f"commander device lock --debug {status} --serialno {segger_id} --device {self.ble_chip}"
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"lock_flash_ble: {stdout}", "cmd")
        success = ("Chip successfully unlocked" in stdout or "Chip successfully locked" in stdout)
        if success:
            print(f"Lock flash status: {status.upper()} SUCCESS")
            return True, stdout    
        else:
            print(f"Lock flash status: {status.upper()} FAIL")
            return False, stdout

    def erase_flash_ble(self, segger_id):
        cmd = f"commander device masserase --serialno {segger_id} --device {self.ble_chip}"
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"erase_flash_ble: {stdout}", "cmd")
        success = ("Flash was erased successfully" in stdout and "DONE" in stdout)
        if success:
            print("Erase flash status: SUCCESS")
            return True, stdout
        else:
            print("Erase flash status: FAIL")
            return False, stdout

    def write_in_flash_ble(self, file_path, segger_id):
        cmd = f"commander flash {file_path} --serialno {segger_id} --device {self.ble_chip}"
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"write_in_flash_ble: {stdout}", "cmd")
        success = ("Flashing completed successfully" in stdout and "DONE" in stdout)
        if success:
            print("Write in flash status: SUCCESS")
            return True, stdout
        else:
            print("Write in flash status: FAIL")
            return False, stdout
        
    def verify_flash_ble(self, segger_id, version):
        cmd = f"commander nvm3 read --serialno {segger_id} --device {self.ble_chip}"
        retcode, stdout, stderr = self.run_prompt_command(cmd)
        self.debug_message(f"read_from_flash_ble: {stdout}", "cmd")

        version_ascii = ' '.join(f"{ord(c):02X}" for c in version)
        print(version)
        print(version_ascii)

        success = (version_ascii in stdout)
        if success:
            print("Read from flash status: SUCCESS and version bytes found")
            return True, stdout
        else:
            print("Read from flash status: FAIL or version bytes not found")
            return False, stdout
