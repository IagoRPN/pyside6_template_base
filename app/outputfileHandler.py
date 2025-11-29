import os
import datetime
from app.qt_core import *
from app.error_handler import *
from pathlib import Path
from app.app_functions import app_functions_emitter

output_file = None

def create_file():
    global output_file
    debug_message = app_functions_emitter.debug
    now = datetime.datetime.now()
    day = now.day
    month = now.month
    year = now.year
    filename = f"Seriais_Expedidos_{day}_{month}_{year}.csv"
    script_dir = Path(__file__).resolve().parent
    project_dir = script_dir.parent
    new_folder = project_dir/"Arquivos de Expedição"
    try:
        new_folder.mkdir(exist_ok=False)
        output_file = new_folder/filename
        
        with output_file.open("w") as f:
            f.writelines("ITEM ACUM, SERIAL, MODELO, PARTNUMBER, DATA, HORA\n")
            debug_message(f"{output_file} created", None)

    except FileExistsError:
        output_file = new_folder/filename
        debug_message(f"{output_file} already exists", None)
    except Exception as e:
        debug_message(e, None)

def write_file(item: int, device_id: str, model: str, partnumber: str):
    debug_message = app_functions_emitter.debug
    now = datetime.datetime.now()
    now_string_date = now.strftime("%d-%m-%Y")
    now_string_time = now.strftime("%H:%M:%S")
    global output_file
    try:
        if not output_file:
            raise ValueError("Output file path is not set.")
        with open(output_file, 'a') as f:
            line = f"{item},{device_id},{model},{partnumber},{now_string_date},{now_string_time}\n"
            f.writelines(line)
            debug_message(f"line wrote: {line}", None)
            return True
    except PermissionError:
         return False
         
def get_last_count():
    global output_file
    debug_message = app_functions_emitter.debug
    try:
         with open(output_file, 'r') as f:
              content = f.read()
              content_list = content.splitlines()
              
              last_line = content_list[-1]
              count = last_line.split(',')
              print(count[0])
              if count[0] == "ITEM ACUM":
                   return 0
              return int(count[0])
    except FileNotFoundError:
        debug_message("File not found", None)
        return 0
    except Exception as e:
        debug_message(e, None)