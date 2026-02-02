# AIoT-UCIdataset: Environmental Data Ingestion System
> This repository provides a robust framework for real-time environmental data acquisition using ESP32 microcontrollers and environmental sensors. The system is designed to generate high-quality datasets for AIoT research, featuring session-based data logging and modular configuration.

## Technical Overview
The system architecture consists of an ESP32 firmware responsible for sensor data acquisition and a Python-based ingestion pipeline. Data is transmitted via Serial communication from sensors including the DHT22 (Temperature and Humidity), SGP30 (eCO2 and TVOC), and an LDR (Light intensity).

The ingestion script handles real-time timestamping, ensuring data integrity by utilizing the host machine's system clock. To prevent data loss and facilitate experiment tracking, the system organizes files into unique session directories named by the start time (YYYYMMDD_hhmmss). Data is partitioned into CSV files at user-defined intervals to ensure manageable file sizes and prevent corruption during long-term collection.

## Execution Instructions
1. Hardware Setup: Connect the DHT22 to pin G25, the SGP30 to pins G21 (SDA) and G22 (SCL), and the LDR to pin G34 of the ESP32. Flash the provided firmware to the board.
2. Environment Preparation: Ensure Python is installed. Install the necessary dependencies by executing: pip install -r requirements.txt
3. System Configuration: Modify the config.yml file to match your environment. Parameters include the Serial PORT (e.g., COM7), BAUD_RATE, X_MINUTES (file rotation interval), and the SAVE_DIR for the ingested data.
4. Data Collection: Close any software currently accessing the Serial port (such as the Arduino Serial Monitor). Run the ingestion script: 
```python
python collect_data.py
```

## Data Schema

| Column Name | Description | Units / Format |
| :--- | :--- | :--- |
| Timestamp | The system time when the record was logged | YYYY-MM-DD HH:MM:SS |
| Temp_C | Ambient temperature | Degrees Celsius |
| Hum_Pct | Relative humidity | Percentage |
| Light_Raw | Raw analog values for light intensity | Integer |
| eCO2_ppm | Equivalent CO2 concentration | Parts per million |
| TVOC_ppb | Total Volatile Organic Compounds | Parts per billion |