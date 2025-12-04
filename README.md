#  Port Scanner PRO – Python (Multithreading + Banner Grabbing)

Herramienta profesional de enumeración de puertos desarrollada en Python.  
Incluye **multithreading**, **banner grabbing**, **salida coloreada**, **guardado de resultados** y **argumentos desde la terminal**, similar al uso de Nmap.

Ideal para:
- ✔ Laboratorios de TryHackMe  
- ✔ HackTheBox  
- ✔ Auditorías autorizadas  
- ✔ CTFs  
- ✔ Aprendizaje de Python ofensivo

---

##  Características

-  **Multithreading** → escaneo muy rápido  
-  **Banner Grabbing** → identifica versiones de servicios  
-  **Colores con colorama** para output profesional  
-  Exporta resultados a **.txt** y **.json**  
-  **Argumentos por consola** (`-ip`, `-p`)  
-  Código limpio y ordenado  
-  Compatible con **Linux / Kali / Parrot / Ubuntu**  
-  **No requiere root** (excepto puertos <1024)

---

## Instalación en Linux (Kali, Parrot, Ubuntu)

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/ezequielcabj9/port-scanner-pro.git

Uso
 Ejecución básica
python3 scanner_pro.py -ip 127.0.0.1 -p 1-1024

 Escaneo de una máquina de TryHackMe
python3 scanner_pro.py -ip 10.10.213.17 -p 1-2000

 Escaneo de una red local
python3 scanner_pro.py -ip 192.168.1.15 -p 20-500

 Uso con sudo (solo si escaneás puertos <1024)
sudo python3 scanner_pro.py -ip 192.168.1.10 -p 1-100

📄 Output generado

La herramienta crea automáticamente:

scanner_resultado.txt
scanner_resultado.json


Ambos contienen todos los puertos abiertos identificados y banners detectados.

 Ejemplo de salida
[+] 135 OPEN
[+] 445 OPEN

===== PUERTOS ABIERTOS =====

Puerto 135 - sin banner
Puerto 445 - sin banner

Tiempo total: 0.72 segundos

 Hacer la herramienta global (ejecutable tipo Nmap)

Opcional, pero queda épico en Kali.

1️⃣ Convertir en ejecutable
sudo chmod +x scanner_pro.py

2️⃣ Mover a /usr/local/bin/
sudo mv scanner_pro.py /usr/local/bin/portscan

3️⃣ Ejecutar desde cualquier lugar
portscan -ip 10.10.10.10 -p 1-5000


 Ahora funciona como una herramienta del sistema.

 Créditos

Autor: Ezequiel Painceira
Propósito: Práctica de Python ofensivo y creación de herramientas reales para auditoría y CTFs.
