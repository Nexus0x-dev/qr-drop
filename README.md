# qr-drop

A lightweight Python CLI utility to quickly share a single file or an entire directory over your local network (LAN) via a terminal ASCII QR code.

## Screenshot

![Terminal QR output](./Screenshot.png)


## Features

- **Automatic LAN IP Detection**: Automatically resolves your local network IP address without sending external traffic.
- **Terminal QR Code**: Generates an accessible local URL (port `8000`) and renders an ASCII QR code directly in the terminal for instant mobile scanning.
- **Single File & Directory Support**:
  - **Single File**: Restricts HTTP access strictly to the target file, preventing accidental exposure of sibling files in the same directory.
  - **Directory**: Serves a clean directory listing so connected devices can browse and download files directly via a web browser.
- **Multi-threaded & Clean Shutdown**: Powered by `ThreadingHTTPServer` with client IP request logging and graceful shutdown via `Ctrl + C`.

## Requirements

- Python 3.x
- `qrcode` library:
  ```bash
  pip install qrcode
  ```
- Enter the absolute path to the file or directory you want to share (e.g., /home/admin/dotfiles/assets).

- Scan the generated ASCII QR code with your phone's camera (on the same Wi-Fi/LAN) to open the download page.

- Press Ctrl + C in the terminal to stop the server when finished.

## Usage
Run the script:
```bash
python3 drop.py
```

## Security Notes
- Files are served over plain HTTP; use this tool only on trusted local networks.

- Make sure your system firewall allows incoming connections on port 8000 if other devices cannot connect.
