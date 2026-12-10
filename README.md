# CamUI for PiCamera2

![CamUI for PiCamera2](https://github.com/monkeymademe/CamUI/blob/main/static/img/camuilogosideways.png)

## Overview

CamUI for picamera2 is a lightweight web interface for the Raspberry Pi camera module, built on the picamera2 Python library and using Flask. This project provides a user interface to configure camera settings, capture photos, and manage images in a basic gallery.

### Old Demo

New Demo video will be coming soon!

(If you would like to see the old demo its down below)

[![Watch the Demo here](https://img.youtube.com/vi/K_pSdu5fv1M/0.jpg)](https://www.youtube.com/watch?v=K_pSdu5fv1M)

## Features

- **Camera Control:** Easily configure camera settings such as image rotation, exposure, white balance settings, and many more. Take control of your Raspberry Pi Camera and instantly see the feedback!
- **Capture Photos:** Take photos with a single click and save them to the image gallery!
- **Image Gallery:** View, edit, delete, and download your images in a simple gallery interface.
- **Use the stream url:** Video and Snapshot URL's are available to use in applications like OBS, VLC, Home assistent and Octoprint
- **Multi Camera Support!:** If you are on a Raspberry Pi5 you can connect 2 cameras at the same time CamUI supports using both at the same time
 
## Whats new from the old Picamera2 WebUI

This project was formarally known as 'Picamera2 WebUI' but the name made me feel that it was an edit of picamera2 which its not, its a extra control layer that pulls at picamera2's strings. 

- **App Name:** Its now CamUI for picamera2
- **More effecant code:** Now v2 of CamUI will load faster and deal with camera issues better and can be maintained more easilly if more settings are added to picamera2
- **Desktop and Mobile mode:** You can choose which template to use that suits your need. New Mobile mode means you get a more touch friendly UI!
- **Settings all in one place:** Sensor mode has been moved to the camera controls so everything is together.
- **Capture higher resolution images:** Before images where captured from the video feed. Now there will be a switch in camera modes when capturing photos meaning you get the maximum resoltuion and quality even when your video stream is set to low.
- **Basic Edit mode in Image Gallery:** If you need to rotate or tweak your image after the fact, you can now do that with some basic edit options in the image gallery
- **Fetching Metadata:** fetching sensor metadata is now possible.
- **Removed feature - GPIO:** GPIO has been removed from this version as it needs more work done to get this feature right.

## What is Picamera2 Library

This project utilizes the Picamera2 Python library. Picamera2 is the libcamera-based replacement for Picamera which was a Python interface to the Raspberry Pi's legacy camera stack. 
For more information about Picamera2, visit [Picamera2 GitHub Repository](https://github.com/raspberrypi/picamera2).

## Author

- **James Mitchell**

## Getting Started

Note: Please also see [Compatibility](#compatibilty) below

### Preinstalls / Dependencies

The drop-rpi plugin requires the core package installed in the same Python
environment that runs CamUI. Install Flask and Pillow in its virtual
environment; install NumPy, OpenCV, Picamera2, and libcamera from Raspberry Pi
OS packages. The virtual environment must use `--system-site-packages` so the
camera libraries remain visible.

### drop-rpi NDVI / Calibration plugin

This checkout ships a `drop_webui` plugin (`plugins/drop_rpi.py`) that adds
NDVI and Calibration tabs. It locates the parent drop-rpi checkout
automatically, or uses `DROP_RPI_DIR` when CamUI is elsewhere. If the core
package is missing, startup reports how to install it into the CamUI
environment instead of silently disabling the plugin.

### Installation

1. Install the Raspberry Pi OS packages used by the core and camera stack:
```bash
sudo apt update
sudo apt install python3-full python3-numpy python3-opencv python3-picamera2 python3-libcamera
```
2. Clone this repository and its CamUI submodule:
```bash
git clone --recurse-submodules git@github.com:pivotvra/drop-rpi.git
```
3. Enter the checkout, create a Pi-compatible virtual environment, and install
the package and CamUI's user-space dependencies:
```bash
cd drop-rpi
python3 -m venv --system-site-packages .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m pip install -r CamUI/requirements.txt
```
4. Start CamUI from the checkout root and access the web interface through
your browser:
```bash
.venv/bin/python CamUI/app.py
```
5. From a device connected to the same network, open `http://<pi-ip>:8080/`.

### Performance options

The live feed is limited to keep CPU and RAM usage low on the Pi:

- `--max-fps 15` (env `CAMUI_MAX_FPS`): frame-rate cap of the live feed / video mode.
- `--max-live-width 1640` (env `CAMUI_MAX_LIVE_WIDTH`): the live feed uses the largest available resolution not wider than this (`0` = no cap). Still captures always use the full still resolution.

```bash
.venv/bin/python CamUI/app.py --max-fps 10 --max-live-width 1280
```

## Running as a service

Use the virtual-environment interpreter created above so the service sees both
the installed drop-rpi package and Raspberry Pi OS camera libraries. Replace
`/home/pi/drop-rpi` with the checkout path:
  
```bash
[Unit]
Description=CamUI Server
After=network.target
[Service]
Type=simple
WorkingDirectory=/home/pi/drop-rpi/CamUI
Environment=DROP_RPI_DIR=/home/pi/drop-rpi
ExecStart=/home/pi/drop-rpi/.venv/bin/python /home/pi/drop-rpi/CamUI/app.py
Restart=always
[Install]
WantedBy=multi-user.target
```
- Save the file
- Run `sudo systemctl start picamera2-webui.service` to start the service 
- Run the following to check the service is running `sudo systemctl status picamera2-webui.service`
- Run the following to enable the service to its running on reboot `sudo systemctl enable picamera2-webui.service`
  
## Compatibilty

- **Raspberry Pi OS / Debian**

Please be aware that due to dependencies on newer versions of Picamera2 (see below) and Libcamera this project only works on Raspberry Pi OS Bookworm (or newer). Issues have been reported with older versions (e.g. Bullseye) not functioning due to libcamera no longer being updated on older versions of the Raspberry Pi OS. The recommendation, even on older Pi's, is to use Bookworm (or newer).

- **Picamera2**

Please check [Picamera installation Requirements](https://github.com/raspberrypi/picamera2?tab=readme-ov-file#installation). Your operating system may not be compatible with Picamera2.

There has been some reported issues with the PiCamera2 on older Raspberry Pi's: ```OSError: [Errno 12] Cannot allocate memory``` https://github.com/raspberrypi/picamera2/issues/972#issuecomment-1980573868

- **Hardware**

Raspberry Pi Compatibilty: 

- Pi 5 (8GB): Perfect
- Pi 5 (4GB): Perfect
- Pi 4 (4GB): Users reported issues with higher resoltuions 
- Pi 3B: Untested with v2 likely issues with higher resolutions
- Pi Zero v2: Slower lower frame rate on feed but very useable recomend lower resolutions
- Pi Zero v1: Untested
- Older Pi's (Model A, 2B etc): Untested but expected not to work well.

## New Cameras

New cameras can be added if they are picamera2 compatible. If you wish your camera to be added to the system permantly then run the diagnostic.py file and paste the output into a new issue on this repo

## Known issues 

- ScalerCrop is not working correctly
- Saving config is currently optimal and will be reworked for the next release
  
## Copyright and license

Code and documentation copyright 2024 the Picamera2 WebUI Authors. Code released under the MIT License. Docs released under Creative Commons.
