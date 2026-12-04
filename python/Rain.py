import os
import serial
import gspread
import re
import time
from datetime import datetime

# Arduino connection
arduino = serial.Serial(os.environ["RAIN_SERIAL_PORT"], 9600, timeout=2)
time.sleep(2)

# Google Sheets connection
SPREADSHEET_ID = os.environ["RAIN_SPREADSHEET_ID"]
sheet = client.open_by_key(SPREADSHEET_ID).sheet1

# Add headers if the sheet is empty
if not sheet.get_all_values():
    sheet.append_row(["Time", "Rain Sensor Value"])

print("Arduino connected. Sending data to Google Sheets...")

try:
    while True:
        line = arduino.readline().decode("utf-8", errors="ignore").strip()

        match = re.search(r"Rain Sensor Value:\s*(\d+)", line)

        if match:
            rain_value = int(match.group(1))
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            sheet.append_row([current_time, rain_value])

            print(current_time, rain_value)

except KeyboardInterrupt:
    print("Data collection stopped.")

finally:
    arduino.close()