import subprocess
import platform
import os


def executar_ping(host):
    # Defini o parametro de contagem baseado no sistema operacional
    # No windows e `-n`, no linux/macOs  e `-c`
    parametro = '-n' if platform.system().lower() == 'windows' else '-c'
    comando = ['ping', parametro, '1', host]
    # Executa o comando
    return subprocess.run(
        comando,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )


def extrair_dados(saida):
    latencia = None
    perda = None
    rtt_medio = None
    
    for linha in saida.splitlines():
        linha_lower = linha.lower()
    
   # Latencia
        if any(k in linha_lower for k in ["time=", "tempo"]):
            for parte in linha.split():
                if "=" in parte and ("time" in parte or "tempo" in parte):
                    latencia = parte.split("=")[1]


   # Perda
        elif any(k in linha_lower for k in ["packet loss", "perda"]):
           for parte in linha.split():
               if "%" in parte:
                   perda = parte


   # RTT
        elif any(k in linha_lower for k in ["rtt", "média"]):
            if "=" in linha:
                valores = linha.split("=")[1].strip()
                rtt_medio = valores.split("/")[1]
    
    return latencia, perda, rtt_medio


def verificar_alerta(host, latencia, perda, status):
    if status == "offline":
        print(f"Alerta: {host} esta OFFLINE")

    elif latencia is not None  and float(latencia) > 100:
        print(f"Alerta: Alta latencia em {host} ({latencia} ms")

    elif perda is not None and "0%" not in perda:
        print(f"Alerta: Perda de pacotes em {host} ({perda}")


def mostrar_resultado(host, res):
    if res.returncode == 0:
        latencia, perda, rtt = extrair_dados(res.stdout)
        print(f"\nHost: {host}")
        print(f"Latencia: {latencia}")
        print(f"Perda: {perda}")
        print(f"Rtt Medio: {rtt} ms")
        
        verificar_alerta(host, latencia, perda, "Online")
        salvar_resultado(host, latencia, perda, "Online")

    else:
        erro = res.stderr.strip() or res.stdout.strip()
        print(f"\nHost: {host}")
        print("Status: Offiline X")
        print("Erro:", erro)

        verificar_alerta(host, None, "100%", "Offline")   
        salvar_resultado(host, None, "100%", "Offline")


# Salvar em um arquivo csv
def salvar_resultado(host, latencia, perda, status):
    arquivo_existe = os.path.exists("resultado.csv")

    with open("resultado.csv", "a") as f:
        if not arquivo_existe:
            f.write("host,latencia,perda,status\n")

        f.write(f"Host: {host}, Latencia: {latencia}, Perda: {perda}, Status: {status}\n")


# Loop principal
hosts = []

while True:
    host = input("Digite um host ou 'sair':")
   
    if host.lower() == "sair":
       break
    hosts.append(host)
 

# Execucao:
for host in hosts:
    resultado = executar_ping(host)
    mostrar_resultado(host, resultado)


 
