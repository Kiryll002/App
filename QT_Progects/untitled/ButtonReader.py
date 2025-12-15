# This Python file uses the following encoding: utf-8
import serial
import threading
import time

class ButtonReader(threading.Thread):
    def __init__(self, port="/dev/ttyACM0", baudrate=9600, callback=None):
        super().__init__()
        self.port = port
        self.baudrate = baudrate
        self.callback = callback
        self.running = True

        try:
            self.ser = serial.Serial(port, baudrate, timeout=0.1)
            print(f"[OK] Opened serial port {port}")
        except Exception as e:
            print(f"[ERROR] Cannot open serial port {port}: {e}")
            self.ser = None

    def run(self):
        print("[ButtonReader] THREAD STARTED")

        if self.ser is None:
            print("[ButtonReader] NO SERIAL PORT")
            return

        while self.running:
            data = self.ser.read(5)

            # Просто выводим всё, что приходит
            if data:
                print("[ButtonReader] RAW:", data)

                if self.callback:
                    print("[ButtonReader] Calling callback")
                    self.callback(data)

            time.sleep(0.05)


