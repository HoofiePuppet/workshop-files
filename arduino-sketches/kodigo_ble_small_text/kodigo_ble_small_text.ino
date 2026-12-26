/*
  Kodigo BLE captions - ESP32-C3 + 0.96" SSD1306 (128x64 I2C)
  STATUS: v0.2 smaller text, tested on hardware 12/26/26; v0.1 tested 12/22/26 (ESP32 package 3.3.13; 4.x needs a rewrite).
  Receives lines from the Kodigo app over Bluetooth (Nordic UART):
    C:<text>  finished caption     P:<text>  line still being spoken     X:  clear
  Wiring: GND-GND, VCC-3V3, SCL-GPIO9, SDA-GPIO8
  Arduino IDE: ESP32C3 Dev Module, USB CDC On Boot = Enabled, library U8g2, esp32 package 3.3.x.
  (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
*/
#include <Wire.h>
#include <U8g2lib.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <freertos/stream_buffer.h>

#define SDA_PIN 8
#define SCL_PIN 9
#define MARGIN  9          // px kept clear left and right (lens cuts the edges)
#define ROW_H   13
#define TOP     6          // px kept clear above the text
#define FONT    u8g2_font_6x12_tf   // smaller still: u8g2_font_5x8_tf
#define ROWS    4
#define NUS    "6e400001-b5a3-f393-e0a9-e50e24dcca9e"
#define NUS_RX "6e400002-b5a3-f393-e0a9-e50e24dcca9e"

U8G2_SSD1306_128X64_NONAME_F_HW_I2C u8g2(U8G2_R0, U8X8_PIN_NONE);
const bool MIRROR = true;  // false = read the screen directly

StreamBufferHandle_t rx;            // Bluetooth task -> loop()
volatile bool connected = false, changed = true;
String line, partial, rows[ROWS];   // rows = finished captions, newest last

class KodigoServerCB : public BLEServerCallbacks {
  void onConnect(BLEServer*)    { connected = true;  changed = true; }
  void onDisconnect(BLEServer*) { connected = false; changed = true; BLEDevice::startAdvertising(); }
};
class KodigoRxCB : public BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic* c) {
    auto v = c->getValue();
    xStreamBufferSend(rx, v.c_str(), v.length(), 0);
  }
};

// The font has no curly quotes, long dashes or ellipsis: swap in plain ones
void plain(String& s) {
  s.replace("\xE2\x80\x98", "'");  s.replace("\xE2\x80\x99", "'");
  s.replace("\xE2\x80\x9C", "\""); s.replace("\xE2\x80\x9D", "\"");
  s.replace("\xE2\x80\x93", "-");  s.replace("\xE2\x80\x94", "-");
  s.replace("\xE2\x80\xA6", "...");
}

void push(String* r, const String& s) {
  for (int i = 0; i < ROWS - 1; i++) r[i] = r[i + 1];
  r[ROWS - 1] = s;
}

// Word wrap into r[], scrolling up. Very long words are split.
void wrap(String text, String* r) {
  const int maxW = 128 - 2 * MARGIN;
  String cur;
  text.trim();
  while (text.length()) {
    int sp = text.indexOf(' ');
    String word = sp < 0 ? text : text.substring(0, sp);
    text = sp < 0 ? String() : text.substring(sp + 1);
    if (!word.length()) continue;
    String t = cur.length() ? cur + " " + word : word;
    if (u8g2.getUTF8Width(t.c_str()) <= maxW) { cur = t; continue; }
    if (cur.length()) push(r, cur);
    while (u8g2.getUTF8Width(word.c_str()) > maxW) {
      int n = word.length() - 1;
      while (n > 1 && ((word[n] & 0xC0) == 0x80 || u8g2.getUTF8Width(word.substring(0, n).c_str()) > maxW)) n--;
      push(r, word.substring(0, n));
      word = word.substring(n);
    }
    cur = word;
  }
  if (cur.length()) push(r, cur);
}

void handle(String s) {
  if (s.length() < 2 || s[1] != ':') return;
  char kind = s[0];
  String text = s.substring(2);
  plain(text);
  if (kind == 'C')      { wrap(text, rows); partial = ""; }
  else if (kind == 'P') { partial = text; }
  else if (kind == 'X') { for (auto& r : rows) r = ""; partial = ""; }
  else return;
  changed = true;
}

void draw() {
  String view[ROWS];
  for (int i = 0; i < ROWS; i++) view[i] = rows[i];
  if (partial.length()) wrap(partial, view);

  u8g2.clearBuffer();
  bool empty = true;
  for (int i = 0; i < ROWS; i++) {
    if (!view[i].length()) continue;
    empty = false;
    u8g2.drawUTF8(MARGIN, TOP + (i + 1) * ROW_H - 2, view[i].c_str());
  }
  if (empty) {
    u8g2.drawUTF8(MARGIN, 28, "KODIGO");
    u8g2.drawUTF8(MARGIN, 46, connected ? "Connected" : "Waiting...");
  }
  u8g2.sendBuffer();
}

void setup() {
  Serial.begin(115200);
  Wire.begin(SDA_PIN, SCL_PIN);
  u8g2.begin();
  u8g2.setDisplayRotation(MIRROR ? U8G2_MIRROR : U8G2_R0);
  u8g2.setFont(FONT);

  rx = xStreamBufferCreate(2048, 1);
  BLEDevice::init("Kodigo");
  BLEServer* server = BLEDevice::createServer();
  server->setCallbacks(new KodigoServerCB());
  BLEService* svc = server->createService(NUS);
  svc->createCharacteristic(NUS_RX,
      BLECharacteristic::PROPERTY_WRITE | BLECharacteristic::PROPERTY_WRITE_NR)->setCallbacks(new KodigoRxCB());
  svc->start();
  BLEAdvertising* adv = BLEDevice::getAdvertising();
  adv->addServiceUUID(NUS);
  adv->setScanResponse(true);
  BLEDevice::startAdvertising();
  Serial.println("Kodigo: advertising");
}

void loop() {
  uint8_t b;
  while (xStreamBufferReceive(rx, &b, 1, 0) == 1) {
    if (b == '\n') { Serial.println(line); handle(line); line = ""; }
    else if (line.length() < 600) line += (char)b;
  }
  if (changed) { changed = false; draw(); }
  delay(5);
}

