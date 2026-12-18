#!/bin/bash
# Kuwago V4 live view installer. Run:  sudo bash kuwago-install.sh   (kuwago.py must sit next to it)
set -e
[ "$(id -u)" = 0 ] || { echo "Run with sudo"; exit 1; }
apt-get update
apt-get install -y --no-install-recommends python3-picamera2 python3-numpy python3-pil python3-gpiozero python3-lgpio fonts-dejavu-core
mkdir -p /opt/kuwago

HERE="$(cd "$(dirname "$0")" && pwd)"
[ -f "$HERE/kuwago.py" ] || { echo "kuwago.py must be in the same folder as this installer"; exit 1; }
install -m 755 "$HERE/kuwago.py" /opt/kuwago/kuwago.py

[ -f /boot/firmware/kuwago.conf ] || cat > /boot/firmware/kuwago.conf <<'CONF'
# Kuwago settings. Change, save, restart the Pi.
filter = green      # green or bw
eye_shift = 0       # pixels; bigger = two pictures further apart, smaller (negative) = closer
rotate = 0          # 180 if the picture is upside down
mirror = 0          # 1 if left and right are swapped
idle_minutes = 30   # warning and then shutdown after this many minutes without a button press (0 = never)
warn_seconds = 30   # countdown on the warning screen
button_pin = 21     # GPIO number of the continue button (GPIO21 = pin 40, other leg to GND pin 39)
hold_seconds = 3    # hold the button this long to shut down safely (then unplug power)
logo_size = 44      # owl mark width in pixels
logo_opacity = 30   # percent, 10-50 (cannot be switched off)
logo_inset = 40     # pixels up from the bottom edge of each eye (raise it if the lens cuts it off)
CONF
grep -q idle_minutes /boot/firmware/kuwago.conf || cat >> /boot/firmware/kuwago.conf <<'CONF'
idle_minutes = 30   # warning and then shutdown after this many minutes without a button press (0 = never)
warn_seconds = 30   # countdown on the warning screen
button_pin = 21     # GPIO number of the continue button (GPIO21 = pin 40, other leg to GND pin 39)
CONF
grep -q hold_seconds /boot/firmware/kuwago.conf || cat >> /boot/firmware/kuwago.conf <<'CONF'
hold_seconds = 3    # hold the button this long to shut down safely (then unplug power)
logo_size = 44      # owl mark width in pixels
logo_opacity = 30   # percent, 10-50 (cannot be switched off)
logo_inset = 40     # pixels up from the bottom edge of each eye (raise it if the lens cuts it off)
CONF

cat > /etc/systemd/system/kuwago.service <<'UNIT'
[Unit]
Description=Kuwago live view
Conflicts=getty@tty1.service
After=getty@tty1.service

[Service]
ExecStartPre=/bin/sh -c 'setterm --cursor off --blank 0 >/dev/tty1 || true'
ExecStart=/usr/bin/python3 /opt/kuwago/kuwago.py
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
UNIT
systemctl daemon-reload
systemctl enable kuwago.service
echo
echo "Installed. Start now:  sudo systemctl start kuwago"
