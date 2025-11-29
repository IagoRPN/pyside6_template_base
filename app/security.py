
from app.qt_core import *
import os
import sys
import argparse
import numpy as np
import json
from tkinter import filedialog
import shutil
from cryptography.fernet import Fernet
import random
import string
from app.qt_core import local_path

def encrypt_data(data):
    fernet_key = current_fernet_key()

    if fernet_key is None:
        raise ValueError("Fernet key not found. Cannot encrypt login data.")

    json_data = json.dumps(data, ensure_ascii=False, default=str)
    return fernet_key.encrypt(json_data.encode('utf-8'))

def decrypt_data(encrypted_data):
    fernet_key = current_fernet_key()
    if fernet_key is None:
        raise ValueError("Fernet key not found. Cannot decrypt login data.")

    decrypted_data = fernet_key.decrypt(encrypted_data)
    return json.loads(decrypted_data.decode('utf-8'))

def setup_security():
    path = os.path.join(local_path(), "application")

    if not os.path.exists(path):
        os.makedirs(path)
        # Optionally set folder as hidden
        import ctypes
        FILE_ATTRIBUTE_HIDDEN = 0x02
        ctypes.windll.kernel32.SetFileAttributesW(path, FILE_ATTRIBUTE_HIDDEN)

    try:
        key_dict = read_all_files_in_path(path)
        if key_dict:
            for key, value in key_dict.items() :
                print(f"Fernet key in folder: {key} | {value}")
        else:
            generate_fernet_key()
    except FileNotFoundError:
        generate_fernet_key()
        # select_and_copy_file(local_data_folder)

def read_all_files_in_path(folder):
    file_contents = {}  # Use plural to reflect multiple entries
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        if os.path.isfile(file_path) and '.' not in filename:
            try:
                with open(file_path, "r") as f:
                    content = f.read()
                    file_contents[filename] = content
            except Exception as e:
                print(f"Error reading file '{file_path}': {e}")
    return file_contents


def read_all_files_in_folder(folder):
    filepath, _ = QFileDialog.getOpenFileName(
        parent=None,
        caption="Open File",
        dir=".",  # Initial directory
        filter="Text Files (*.txt);;All Files (*.*)"  # File filter
    )
    if filepath:
        print(f"Selected file: {filepath}")
        try:
            with open(filepath, 'r') as file:
                file_name = os.path.basename(filepath)
                print(f"File name: {file_name}")

                file_content = file.read()
                print(f"File Content: {file_content}")
        except Exception as e:
            print(f"Error reading file: {e}")

def generate_fernet_key():
    path = os.path.join(local_path(), "application")
    key = Fernet.generate_key()

    os.makedirs(path, exist_ok=True)
    key_path = os.path.join(path, generate_random_hash(length=32))
    with open(key_path, "wb") as f:
        f.write(key)
    print(f"Fernet key saved to: {key_path}")
    return key

def current_fernet_key():
    path = os.path.join(local_path(), "application")
    keys = read_all_files_in_path(path)  # This returns a dict: {filename: content}

    for filename, key_str in keys.items():
        try:
            print(f"Trying Fernet key from '{filename}': {key_str}")
            return Fernet(key_str.encode())  # Convert string to bytes
        except Exception as e:
            print(f"Invalid Fernet key in '{filename}': {e}")

    print("No valid Fernet key found.")
    return None

def generate_random_hash(length=10):
    """Generate a random alphanumeric hash of specified length (default: 10)."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
