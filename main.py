import serial
import csv
import time
import os
from datetime import datetime
import yaml

# --- CẤU HÌNH ---
def get_config():
    default_config = {
        'PORT': 'COM7',
        'BAUD_RATE': 115200,
        'X_MINUTES': 0.5,
        'SAVE_DIR': 'data/'
    }
    
    if os.path.exists("config.yml"):
        with open("config.yml", 'r', encoding='utf-8') as f:
            user_config = yaml.safe_load(f)
            return (
                user_config.get('PORT', default_config['PORT']),
                user_config.get('BAUD_RATE', default_config['BAUD_RATE']),
                user_config.get('X_MINUTES', default_config['X_MINUTES']),
                user_config.get('SAVE_DIR', default_config['SAVE_DIR'])
            )
    return (default_config['PORT'], default_config['BAUD_RATE'], 
            default_config['X_MINUTES'], default_config['SAVE_DIR'])

# 1. Load cấu hình
PORT, BAUD_RATE, X_MINUTES, BASE_SAVE_DIR = get_config()

# 2. Tạo mã phiên (Session ID) ngay khi khởi động script
SESSION_ID = datetime.now().strftime("%Y%m%d_%H%M%S")
CURRENT_SESSION_DIR = os.path.join(BASE_SAVE_DIR, SESSION_ID)

# 3. Tạo thư mục phiên
if not os.path.exists(CURRENT_SESSION_DIR):
    os.makedirs(CURRENT_SESSION_DIR)
    print(f"--- ĐÃ TẠO PHIÊN THU THẬP: {SESSION_ID} ---")

def get_new_file_path():
    # Tên file bên trong thư mục phiên
    now = datetime.now().strftime("%H%M%S")
    return os.path.join(CURRENT_SESSION_DIR, f"data_{now}.csv")

print(f"--- THU THẬP DỮ LIỆU: {X_MINUTES}m/file ---")
print(f"--- ĐƯỜNG DẪN: {CURRENT_SESSION_DIR} ---")

try:
    ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
    time.sleep(2) 

    while True:
        file_path = get_new_file_path()
        start_time = time.time()
        
        with open(file_path, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Temp_C", "Hum_Pct", "Light_Raw", "eCO2_ppm", "TVOC_ppb"])
            
            print(f"\n[FILE MOI] {os.path.basename(file_path)}")

            while (time.time() - start_time) < (X_MINUTES * 60):
                if ser.in_waiting > 0:
                    try:
                        line = ser.readline().decode('utf-8', errors='ignore').strip()
                        if line and ',' in line:
                            ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            data_points = line.split(',')
                            
                            writer.writerow([ts] + data_points)
                            f.flush() 
                            print(f"[{ts}] -> {data_points}")
                            
                    except Exception as e:
                        print(f"Error: {e}")
                
                time.sleep(0.1) 

except serial.SerialException:
    print(f"\n[LOI] Khong the ket noi cong {PORT}")
except KeyboardInterrupt:
    print("\n--- STOP ---")
finally:
    if 'ser' in locals() and ser.is_open:
        ser.close()