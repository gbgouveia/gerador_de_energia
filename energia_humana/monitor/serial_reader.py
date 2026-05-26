import serial
import serial.tools.list_ports
import threading
import time

# =========================
# ENCONTRAR ARDUINO
# =========================

def encontrar_arduino():

    portas = serial.tools.list_ports.comports()

    for porta in portas:

        nome = porta.description.lower()

        if (
            "arduino" in nome or
            "usb serial" in nome or
            "ch340" in nome
        ):

            return porta.device

    return None

# =========================
# CONECTAR
# =========================

porta = encontrar_arduino()

if porta is None:
    print("Arduino não encontrado")
    exit()

print(f"Arduino encontrado em: {porta}")

arduino = serial.Serial(porta, 9600, timeout=1)

time.sleep(2)

# =========================
# DADOS GLOBAIS
# =========================

dados = {
    "tensao": 0,
    "rpm": 0,
    "potencia": 0,
    "energia": 0
}

# =========================
# LEITURA CONTÍNUA
# =========================

def leitura_continua():

    global dados

    while True:

        try:

            linha = arduino.readline().decode().strip()

            print(linha)

            valores = linha.split(",")

            if len(valores) == 4:

                dados["tensao"] = float(valores[0])
                dados["rpm"] = float(valores[1])
                dados["potencia"] = float(valores[2])
                dados["energia"] = float(valores[3])

        except Exception as e:

            print("Erro:", e)

# =========================
# THREAD
# =========================

thread = threading.Thread(target=leitura_continua)

thread.daemon = True

thread.start()

# =========================
# FUNÇÃO DJANGO
# =========================

def ler_dados():

    return dados