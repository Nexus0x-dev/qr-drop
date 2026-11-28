from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import socket
from urllib.parse import quote
import qrcode

PORT = 8000


def prompt_target_path() :
    while True:
        raw = input("enter the absolute path (file or directory): ").strip().strip('"').strip("'")
        if not raw:
            print("The path is empty, please try again.\n")
            continue

        target = Path(raw)
        if not target.is_absolute():
            print("Please enter an absolute path.\n")
            continue

        resolved = target.resolve()
        if not resolved.exists():
            print("The path does not exist, please check it.\n")
            continue

        return resolved


def get_local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


def print_qr(url: str) -> None:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=1,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)

    print(f"\nLink to share: {url}\n")
    qr.print_ascii(invert=True)


def make_handler(serve_dir: Path, single_file: str | None = None):
    class DropHandler(SimpleHTTPRequestHandler):
        def do_GET(self):
            if single_file is not None:
                allowed_path = "/" + quote(single_file)
                request_path = self.path.split("?", 1)[0]
                if request_path not in ("/", allowed_path):
                    self.send_error(404, "Only the selected file will be shared.")
                    return
                if request_path == "/":
                    self.path = allowed_path
            return super().do_GET()

        def log_message(self, format: str, *args) -> None:
            client_ip = self.client_address[0]
            msg = format % args
            print(f"[{client_ip}] {msg}")

    return partial(DropHandler, directory=str(serve_dir))


def start_server(target: Path, port: int) -> None:
    local_ip = get_local_ip()

    if target.is_file():
        serve_dir = target.parent
        single_file = target.name
        url = f"http://{local_ip}:{port}/{quote(single_file)}"
        label = f"file: {target}"
    else:
        serve_dir = target
        single_file = None
        url = f"http://{local_ip}:{port}/"
        label = f"thu muc: {target}"

    handler = make_handler(serve_dir, single_file=single_file)
    server = ThreadingHTTPServer(("0.0.0.0", port), handler)

    print_qr(url)
    print(f"Sharing {label}")
    print("Press Ctrl + C to stop the server.\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()
        print("Server closed.")


if __name__ == "__main__":
    selected_target = prompt_target_path()
    start_server(selected_target, PORT)