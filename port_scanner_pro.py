import socket
import threading
import json
import argparse
import time
from colorama import Fore, Style, init

init()  # activar colores en Windows

resultados = []


def grab_banner(s):
    try:
        s.send(b"Hello\r\n")
        banner = s.recv(1024)
        return banner.decode(errors="ignore")
    except:
        return ""


def scan_port(ip, port):
    s = socket.socket()
    s.settimeout(0.5)

    try:
        s.connect((ip, port))
        banner = grab_banner(s)

        resultados.append({
            "port": port,
            "banner": banner.strip() if banner else "sin banner"
        })

        print(Fore.GREEN + f"[+] {port} OPEN" + Style.RESET_ALL)

    except:
        pass
    finally:
        s.close()


def scan_range(ip, start_port, end_port):
    print(Fore.CYAN + f"\nEscanenado {ip} desde {start_port} hasta {end_port}...\n" + Style.RESET_ALL)

    threads = []

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(ip, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    resultados.sort(key=lambda x: x["port"])

    print(Fore.YELLOW + "\n===== PUERTOS ABIERTOS =====\n" + Style.RESET_ALL)
    for r in resultados:
        print(f"Puerto {r['port']} - {r['banner']}")

    with open("scanner_resultado.txt", "w") as f:
        for r in resultados:
            f.write(f"Puerto {r['port']} - {r['banner']}\n")

    with open("scanner_resultado.json", "w") as f:
        json.dump(resultados, f, indent=4)


def parse_args():
    parser = argparse.ArgumentParser(description="Port Scanner Profesional en Python")
    parser.add_argument("-ip", required=False, help="IP objetivo")
    parser.add_argument("-p", required=False, help="Rango de puertos. Ej: 1-1024")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    if not args.ip or not args.p:
        print(Fore.YELLOW + "\nUSO:")
        print("python scanner_pro.py -ip 127.0.0.1 -p 1-500\n" + Style.RESET_ALL)
        exit()

    ip = args.ip

    if "-" in args.p:
        start_port, end_port = args.p.split("-")
        start_port = int(start_port)
        end_port = int(end_port)
    else:
        print(Fore.RED + "El rango debe tener formato 1-1024\n" + Style.RESET_ALL)
        exit()

    inicio = time.time()
    scan_range(ip, start_port, end_port)
    fin = time.time()

    print(Fore.MAGENTA + f"\nTiempo total: {fin - inicio:.2f} segundos\n" + Style.RESET_ALL)
