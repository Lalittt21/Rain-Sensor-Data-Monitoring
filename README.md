# Rain Sensor Data Monitoring

An Arduino Uno project that reads a rain sensor module, sends the readings to a computer over USB serial, and records timestamped values in Google Sheets using Python. A line chart in Google Sheets visualizes **Time vs Rain Sensor Value**.

## Project overview

The Arduino sketch reads the sensor's analog output on **A1** and prints `Rain Sensor Value: <value>` at **9600 baud**, with a one-second delay between readings. The Python collection loop uses PySerial to receive those lines, extracts the numeric value, adds the computer's local timestamp, and appends the pair to the first worksheet of a configured Google spreadsheet using gspread.

The included screenshots are existing project captures. They show raw sensor readings; this project does not calculate rainfall depth or intensity, classify weather, or implement alerts.

## Objectives

- Read the rain sensor module's analog signal with Arduino Uno.
- Transfer readings to a computer through serial communication.
- Store timestamped readings in Google Sheets.
- Display changes over time in a Google Sheets line chart.

## Hardware requirements

- Arduino Uno and USB data cable.
- Rain sensor module with an analog output and sensing plate.
- Jumper wires; a breadboard if required by the module.
- Computer with a USB port and an internet connection.

### Connections

| Rain sensor module | Arduino Uno |
| --- | --- |
| Analog output (AO) | A1 |
| Ground (GND) | GND |
| Supply (VCC) | Supply specified by the module manufacturer |

The code establishes A1 as the signal input. No wiring photograph or module datasheet was available to verify the original supply connection. Check the particular module's voltage requirements before connecting power. The module's digital output is not used by this sketch.

## Software requirements

- Arduino IDE with support for Arduino Uno.
- Python 3 and pip.
- Jupyter Notebook to run the original notebook workflow locally.
- Python packages: `pyserial`, `gspread`, and `google-auth`.
- A Google Cloud project, the Google Sheets and Google Drive APIs enabled, and a service account with a locally stored JSON key.
- A Google spreadsheet shared with that service account as an Editor.

Python dependencies are listed in [`requirements.txt`](requirements.txt). Versions are not pinned because the original environment's package versions were not recorded.

## System architecture and workflow

```text
Rain sensor analog output
          |
          v
Arduino Uno: analogRead(A1)
          |
          | USB serial, 9600 baud
          | "Rain Sensor Value: <value>"
          v
Computer: Python / PySerial
          |
          | Parse value + add local timestamp
          v
gspread + Google authentication
          |
          v
Google Sheets: Time | Rain Sensor Value
          |
          v
Google Sheets line chart
```

The computer provides the internet connection. The Arduino itself does not connect directly to Google Sheets. Chart creation is a manual Google Sheets step, not part of the Python collector.

## Repository contents

```text
Rain-Sensor-Data-Monitoring/
|-- arduino/
|   `-- Lab4_arduino/
|       `-- Lab4_arduino.ino
|-- python/
|   `-- Rain.py
|-- notebooks/
|   `-- Rain_Sensor_Data_Monitoring.ipynb
|-- docs/
|   `-- screenshots/
|       |-- steady-readings.png
|       `-- reading-transition.png
|-- .gitignore
|-- requirements.txt
`-- README.md
```

The Arduino sketch is an unchanged copy of the original. The notebook is a sanitized copy of the original six-cell `Untitled.ipynb`. The Python serial parsing, timestamp generation, worksheet writes, and collection loop are preserved. The published copies replace the original computer's credential path, serial port, and spreadsheet identifier with environment variables. The notebook's authentication cell now opens the configured spreadsheet by ID instead of requiring the original sheet title. Saved notebook outputs, execution counts, and execution metadata have been cleared for publication.

`python/Rain.py` is the existing collection script with configurable port and spreadsheet ID. Like the original script, it expects an authenticated `client` supplied by the surrounding session. Use the notebook for the complete authentication-and-collection workflow. No existing report or hardware photograph was found in the project folder. This README was written from the inspected source and supplied project details.

## Implementation procedure

1. Connect the sensor's analog output to A1 and connect power and ground according to the module specifications.
2. Open `arduino/Lab4_arduino/Lab4_arduino.ino` in Arduino IDE.
3. Select **Arduino Uno** and the board's actual serial port, then upload the sketch.
4. Optionally check the Serial Monitor at **9600 baud**. Close it before starting Python so the port is available to the collector.
5. In your own Google Cloud project, enable the Google Sheets and Google Drive APIs and create a service account. Store its JSON key outside the repository.
6. Create your own Google spreadsheet and share it with the service account's email address with **Editor** access. Sharing with the service account is separate from sharing with your personal Google account.
7. Copy the spreadsheet ID from the part of its URL between `/d/` and `/edit`.
8. Install the Python dependencies and configure the environment variables described below.
9. Start collection, then create a line chart from columns A and B in Google Sheets.

See the official [gspread authentication guide](https://docs.gspread.org/en/latest/oauth2.html) for service account setup and spreadsheet sharing.

## How to execute

Run the following from the repository root. These examples use Windows PowerShell; use your system's equivalent environment-variable syntax on other operating systems.

### 1. Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install notebook
```

### 2. Configure your own local settings

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS = 'C:\path\outside-this-repository\service-account.json'
$env:RAIN_SPREADSHEET_ID = 'YOUR_SPREADSHEET_ID'
$env:RAIN_SERIAL_PORT = 'COM_PORT_FOR_YOUR_ARDUINO'
```

Replace all three placeholders. On Windows, find the port in Arduino IDE or Device Manager. On Linux or macOS, use the board's actual device path instead of a COM port. The JSON file must be your own service account key. The credential path is read from the environment and is never embedded in project code.

These variables apply to the current PowerShell session. This project does not automatically load a `.env` file.

### 3. Start the local notebook and collect data

Launch Jupyter from the same PowerShell session so that the notebook inherits your environment variables:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/Rain_Sensor_Data_Monitoring.ipynb
```

Run the cells from top to bottom with the Python environment above. The empty cells are retained from the original notebook and can be skipped. The authentication cell reads your local JSON key, creates the gspread client, and opens your spreadsheet. The last nonempty cell starts the continuous serial collection loop. Run this locally on the computer connected to the Arduino; a remote notebook environment will not have direct access to its USB serial port.

The collector adds `Time` and `Rain Sensor Value` headers only if the first worksheet is empty. It then appends each successfully parsed reading. Use Jupyter's **Interrupt Kernel** action to stop collection; the loop handles `KeyboardInterrupt` and closes the serial connection in its `finally` block. Do not run multiple collection loops on the same port.

Running `python/Rain.py` directly without supplying `client` is not supported by the original script. If using an existing IPython session, execute the notebook's imports and authentication setup first, then run the script in that same namespace with `%run -i python/Rain.py` from the repository root. The notebook is the recommended execution path.

### 4. Create the line graph

In Google Sheets, select the populated timestamp and value columns, choose **Insert > Chart**, and select a **Line chart**. Use **Time** as the horizontal axis and **Rain Sensor Value** as the series. Include additional rows in the chart's data range if you want subsequent readings to appear.

## Expected output and recorded examples

- Serial output in the format `Rain Sensor Value: <integer>`.
- Console output containing a local timestamp and its parsed reading.
- A worksheet containing `Time` and `Rain Sensor Value` columns.
- A Google Sheets line chart showing the recorded values over time.

Arduino Uno analog readings are raw values in the 0–1023 range, as described in the [Arduino analog input reference](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput/). They are not calibrated rainfall measurements. Actual values depend on the sensor and conditions; the screenshots alone do not establish which conditions were applied.

### Existing capture: steady readings

![Existing Google Sheets graph showing readings near 20](docs/screenshots/steady-readings.png)

This original capture shows readings mostly near 20, with small variations.

### Existing capture: change in sensor readings

![Existing Google Sheets graph showing a transition from about 895 to about 30](docs/screenshots/reading-transition.png)

This original capture shows readings around 894–896 followed by readings around 29–30. The screenshots have been copied without editing and renamed for clarity. A third source screenshot was excluded because it displayed the original service account email address.

## Credentials and privacy

- Keep service account JSON files and private keys outside this repository.
- Use your own spreadsheet and credentials through the environment variables above.
- `.gitignore` excludes JSON files, environment files, common credential/key filenames, Python environments, and notebook checkpoints.
- An ignore rule does not remove files already committed. If a credential is ever committed, stop publishing and revoke or rotate the key through Google Cloud before addressing the repository history.
- Before publishing a notebook in future, inspect all cells, outputs, attachments, and metadata, and clear any sensitive content.

## Practical limitations

- Each parsed reading causes a separate Google Sheets append request. The sketch's one-second interval is not a guarantee of sustained cloud throughput; API quotas, network latency, or errors can interrupt collection.
- The original collector has no retry, batching, or offline buffering mechanism.
- The timestamp comes from the computer when the line is processed, not from an Arduino clock.
- The code has not been rerun against live hardware or a Google spreadsheet as part of publication preparation. Existing screenshots document the earlier run, not a new validation run.
- If you see `SpreadsheetNotFound` or a permission error, verify the spreadsheet ID, enabled APIs, and service account sharing. If the serial port cannot be opened, verify the port and close any other program using it.
