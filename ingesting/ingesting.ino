#include <Wire.h>
#include <DHT.h>
#include <RTClib.h>
#include <Adafruit_CCS811.h>

// Cấu hình chân cắm
#define DHTPIN 2
#define DHTTYPE DHT22
#define LIGHT_PIN A0

DHT dht(DHTPIN, DHTTYPE);
RTC_DS3231 rtc;
Adafruit_CCS811 ccs;

void setup() {
  Serial.begin(9600);
  
  // Khởi tạo các cảm biến
  dht.begin();
  if (!rtc.begin()) {
    // Serial.println("Không tìm thấy RTC");
  }
  if (!ccs.begin()) {
    // Serial.println("Không tìm thấy cảm biến CCS811");
  }

  // Chờ cảm biến CCS811 sẵn sàng
  while(!ccs.available());
}

void loop() {
  // 1. Lấy thời gian từ RTC
  DateTime now = rtc.now();

  // 2. Đọc nhiệt độ và độ ẩm
  float temp = dht.readTemperature();
  float hum = dht.readHumidity();

  // 3. Đọc ánh sáng (Raw)
  int lightRaw = analogRead(LIGHT_PIN);

  // 4. Đọc eCO2 và TVOC
  uint16_t eco2 = 0;
  uint16_t tvoc = 0;
  if (ccs.available()) {
    if (!ccs.readData()) {
      eco2 = ccs.geteCO2();
      tvoc = ccs.getTVOC();
    }
  }

  // XUẤT DỮ LIỆU ĐỊNH DẠNG CSV: 
  // Timestamp, Temp_C, Hum_Pct, Light_Raw, eCO2_ppm, TVOC_ppb

  // In Timestamp (YYYY-MM-DD HH:MM:SS)
  Serial.print(now.year(), DEC); Serial.print("-");
  if(now.month() < 10) Serial.print("0"); Serial.print(now.month(), DEC); Serial.print("-");
  if(now.day() < 10) Serial.print("0"); Serial.print(now.day(), DEC); Serial.print(" ");
  if(now.hour() < 10) Serial.print("0"); Serial.print(now.hour(), DEC); Serial.print(":");
  if(now.minute() < 10) Serial.print("0"); Serial.print(now.minute(), DEC); Serial.print(":");
  if(now.second() < 10) Serial.print("0"); Serial.print(now.second(), DEC);
  
  Serial.print(",");
  
  // In các thông số còn lại
  Serial.print(temp);     Serial.print(",");
  Serial.print(hum);      Serial.print(",");
  Serial.print(lightRaw);  Serial.print(",");
  Serial.print(eco2);     Serial.print(",");
  Serial.println(tvoc);

  delay(2000); // Đợi 2 giây cho lần đọc tiếp theo
}