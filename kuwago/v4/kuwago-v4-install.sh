#!/bin/bash
# Kuwago V4 live view installer. Run:  sudo bash kuwago-install.sh
set -e
[ "$(id -u)" = 0 ] || { echo "Run with sudo"; exit 1; }
apt-get update
apt-get install -y --no-install-recommends python3-picamera2 python3-numpy python3-pil python3-gpiozero python3-lgpio fonts-dejavu-core
mkdir -p /opt/kuwago

cat > /opt/kuwago/kuwago.py <<'PY'
#!/usr/bin/env python3
"""Kuwago V4: camera to screen, one copy per eye."""
import base64, functools, io, math, mmap, signal, subprocess, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CONF = "/boot/firmware/kuwago.conf"

def read_conf(path=CONF):
    c = {"filter": "green", "eye_shift": 0, "rotate": 0, "mirror": 0,
         "idle_minutes": 30, "warn_seconds": 30, "button_pin": 21,
         "hold_seconds": 3, "logo_size": 44, "logo_opacity": 30, "logo_inset": 40, "logo_inset_x": 40}
    try:
        for line in open(path):
            k, sep, v = line.split("#")[0].partition("=")
            k, v = k.strip(), v.strip()
            if sep and k in c:
                try:
                    c[k] = v if k == "filter" else int(v)
                except ValueError:
                    pass
    except OSError:
        pass
    return c

def make_lut(name):
    """camera brightness 0-255 -> RGB565 pixel"""
    v = np.arange(256, dtype=np.uint16)
    if name == "bw":
        return ((v >> 3) << 11) | ((v >> 2) << 5) | (v >> 3)
    return ((v >> 6) << 11) | ((v >> 2) << 5) | (v >> 6)      # green phosphor

def compose(y, out, lut, conf):
    """y = camera brightness (h x w), out = screen buffer (H x W, uint16)"""
    H, W = out.shape
    eye = W // 2
    if conf["rotate"] == 180:
        y = y[::-1, ::-1]
    if conf["mirror"]:
        y = y[:, ::-1]
    h = min(H, y.shape[0])
    w = min(eye, y.shape[1])
    pic = lut[y[(y.shape[0] - h) // 2:][:h]]
    out[:] = 0
    top = (H - h) // 2
    shift = max(-eye // 3, min(eye // 3, conf["eye_shift"]))   # + moves the two pictures apart
    xc = (y.shape[1] - w) // 2
    dx = (eye - w) // 2
    for left, s in ((0, shift), (eye, -shift)):
        x0 = max(0, min(y.shape[1] - w, xc + s))       # slide the crop window, so no black bars
        out[top:top + h, left + dx:left + dx + w] = pic[:, x0:x0 + w]

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BYE = "SHUT DOWN.\nUNPLUG POWER TO TURN OFF"

# Owl mark (alpha mask, owl only, 96 px wide). Drawn small near the bottom of each eye, live view only.
LOGO_B64 = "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"
LOGO_RGB = (160, 255, 160)     # pale green, so it shows over the green picture

@functools.lru_cache(maxsize=8)
def logo_alpha(size, opacity, rotate):
    """-> uint16 array (h x w) of 0-256 blend weights"""
    img = Image.open(io.BytesIO(base64.b64decode(LOGO_B64))).convert("L")
    size = max(16, min(120, size))
    img = img.resize((size, max(1, round(size * img.height / img.width))), Image.LANCZOS)
    if rotate == 180:
        img = img.rotate(180)
    op = max(10, min(50, opacity))              # clamped 10-50 %: no off switch
    return (np.asarray(img, dtype=np.uint32) * op * 256 // (255 * 100)).astype(np.uint16)

def draw_logo(out, conf):
    H, W = out.shape
    eye = W // 2
    a = logo_alpha(conf["logo_size"], conf["logo_opacity"], conf["rotate"])
    h, w = a.shape
    inset = max(0, min(H - h, conf["logo_inset"]))
    y0 = inset if conf["rotate"] == 180 else H - h - inset     # wearer's bottom
    R, G, B = LOGO_RGB[0] >> 3, LOGO_RGB[1] >> 2, LOGO_RGB[2] >> 3
    ix = max(0, min(eye - w, conf["logo_inset_x"]))
    for left in (0, eye):
        # wearer's left: the screen's left edge normally, the right edge when rotated 180
        x0 = left + (eye - w - ix if conf["rotate"] == 180 else ix)
        reg = out[y0:y0 + h, x0:x0 + w]
        r, g, b = (reg >> 11) & 31, (reg >> 5) & 63, reg & 31
        k = 256 - a
        r = (r * k + R * a) >> 8
        g = (g * k + G * a) >> 8
        b = (b * k + B * a) >> 8
        reg[:] = (r << 11) | (g << 5) | b

@functools.lru_cache(maxsize=64)
def render_text(text, eye, H, rotate, size=22):
    """white text centred in one eye -> (bool mask H x eye, band top, band bottom)"""
    try:
        font = ImageFont.truetype(FONT, size)
    except OSError:
        font = ImageFont.load_default()
    img = Image.new("L", (eye, H), 0)
    d = ImageDraw.Draw(img)
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) <= eye - 140:
                cur = t
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    lh = size + 8
    y0 = (H - lh * len(lines)) // 2
    for i, ln in enumerate(lines):
        d.text(((eye - d.textlength(ln, font=font)) / 2, y0 + i * lh), ln, fill=255, font=font)
    if rotate == 180:
        img = img.rotate(180)
    return np.asarray(img) > 100, max(0, y0 - 16), min(H, y0 + lh * len(lines) + 16)

def shift_mask(m, s):
    r = np.zeros_like(m)
    if s > 0:
        r[:, s:] = m[:, :-s]
    elif s < 0:
        r[:, :s] = m[:, -s:]
    else:
        r[:] = m
    return r

def draw_text(out, text, conf):
    H, W = out.shape
    eye = W // 2
    mask, a, b = render_text(text, eye, H, conf["rotate"])
    out[a:b, :] = 0                       # black band so the text reads over the picture
    cols = np.where(mask.any(0))[0]
    room = int(min(cols.min(), eye - 1 - cols.max())) if len(cols) else 0
    sh = max(-room, min(room, conf["eye_shift"]))
    for left, sx in ((0, -sh), (eye, sh)):      # centre the text on each lens
        view = out[:, left:left + eye]
        view[shift_mask(mask, sx)] = 0xFFFF

def screen():
    sys_fb = "/sys/class/graphics/fb0/"
    W, H = map(int, open(sys_fb + "virtual_size").read().split(","))
    bpp = int(open(sys_fb + "bits_per_pixel").read())
    stride = int(open(sys_fb + "stride").read())
    return W, H, bpp, stride

def main():
    conf = read_conf()
    W, H, bpp, stride = screen()
    if bpp not in (16, 32):
        sys.exit("unsupported screen depth %d" % bpp)
    f = open("/dev/fb0", "r+b")
    mm = mmap.mmap(f.fileno(), stride * H)
    mm[:] = bytes(stride * H)                 # blank the console text at once
    from picamera2 import Picamera2
    cam_w = (H * 4 // 3 + 31) // 32 * 32
    tuning = Picamera2.load_tuning_file("ov5647_noir.json")
    cam = Picamera2(tuning=tuning)
    cam.configure(cam.create_video_configuration(
        main={"size": (cam_w, H), "format": "YUV420"},
        raw={"size": (1296, 972)}, buffer_count=4))
    cam.start()
    out = np.zeros((H, W), np.uint16)
    lut = make_lut(conf["filter"])
    btn = None
    try:
        from gpiozero import Button
        btn = Button(conf["button_pin"], pull_up=True, bounce_time=0.05)
    except Exception as e:
        print("button not available:", e, file=sys.stderr)
    t0 = time.monotonic()            # last activity
    limit = conf["idle_minutes"] * 60
    hold = max(1, conf["hold_seconds"])
    down_at = None                   # when the current press began
    halting = False
    stop = []
    signal.signal(signal.SIGTERM, lambda *a: stop.append(1))
    signal.signal(signal.SIGINT, lambda *a: stop.append(1))
    try:
        while not stop:
            y = cam.capture_array("main")[:H, :cam_w]
            compose(y, out, lut, conf)
            draw_logo(out, conf)
            now = time.monotonic()
            down = btn is not None and btn.is_pressed
            if down:
                t0 = now                         # any press (or hold) = still here
                if down_at is None:
                    down_at = now
                held = now - down_at
                if held >= hold:
                    draw_text(out, BYE, conf)
                    halting = True
                elif held >= 0.7:                # short taps show nothing
                    draw_text(out, "KEEP HOLDING TO SHUT DOWN\n\n%d" % math.ceil(hold - held), conf)
            else:
                down_at = None
                if limit > 0 and now - t0 >= limit:
                    left = limit + conf["warn_seconds"] - (now - t0)
                    if left <= 0:
                        draw_text(out, BYE, conf)
                        halting = True
                    else:
                        n = math.ceil(left)
                        draw_text(out, "SHUTTING DOWN IN %d SECOND%s\n\nPRESS THE BUTTON TO STAY ON" % (n, "" if n == 1 else "S"), conf)
            if bpp == 16:
                data = out
            else:
                r, g, b = out >> 11, (out >> 5) & 63, out & 31
                data = ((r.astype(np.uint32) << 19) | (g.astype(np.uint32) << 10) | (b.astype(np.uint32) << 3))
            row = W * bpp // 8
            if stride == row:
                mm[:] = data.tobytes()
            else:
                for i in range(H):
                    mm[i * stride:i * stride + row] = data[i].tobytes()
            if halting:
                subprocess.Popen(["/usr/bin/systemctl", "poweroff"])
                break
    finally:
        cam.stop()
        if not halting:
            mm[:] = bytes(stride * H)     # on halt, keep the last message on the screen

if __name__ == "__main__":
    main()
PY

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
logo_inset_x = 40   # pixels in from the left edge of each eye (raise it if the lens cuts it off)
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
grep -q logo_inset_x /boot/firmware/kuwago.conf || echo "logo_inset_x = 40   # pixels in from the left edge of each eye (raise it if the lens cuts it off)" >> /boot/firmware/kuwago.conf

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
