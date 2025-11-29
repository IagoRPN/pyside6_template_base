import serial
import threading
import serial.tools.list_ports
import queue

class SerialController:
    def __init__(self, port, baudrate, callback=None):
        self.ser = serial.Serial(port, baudrate, timeout=1)
        self.callback = callback
        self.running = True
        self.thread = threading.Thread(target=self.read_loop, daemon=True)
        self.thread.start()

    def read_loop(self):
        while self.running:
            if self.ser.in_waiting:
                data = self.ser.readline().decode(errors='ignore').strip()
                if data:
                    if self.callback:
                        self.callback(data)

    def write_data(self, data):
        if self.ser.is_open:
            if isinstance(data, str):
                data = data.encode()
            self.ser.write(data)
            
    def is_open(self):
        return self.ser.is_open

    def stop(self):
        self.running = False
        self.thread.join()
        self.ser.close()

def list_serial_ports():
    ports = serial.tools.list_ports.comports()
    for port in ports:
        print(f"{port.device}: {port.description}")        
    return ports

