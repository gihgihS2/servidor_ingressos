import socket 
import threading

ingressos_disponiveis = 100
mutex = threading.Lock()


def processar_cliente(conn, addr):
    global ingressos_disponiveis

    print(f"Cliente conectado: {addr}")


    with mutex:
        if ingressos_disponiveis > 0:
            ingressos_disponiveis -= 1
            mensagem = f"Compra realizada! Restam {ingressos_disponiveis} ingressos."
        else:
            mensagem = "Ingressos esgotados."


    conn.send(mensagem.encode())
    conn.close()

def iniciar_servidor():

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    servidor.bind(("0.0.0.0", 8080))
    servidor.listen() 

    print("Servidor aguardando conexões...")

    while True:
        conn, addr = servidor.accept() 

        thread = threading.Thread(
            target=processar_cliente, 
            args=(conn, addr) 
        )
        thread.start() 


iniciar_servidor() 