import socket
import json

HOST = '127.0.0.1'
PORT = 5000

def chamar_rpc(funcao, args):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    requisicao = {
        "funcao": funcao,
        "args": args
    }

    client.send(json.dumps(requisicao).encode())

    resposta = client.recv(1024).decode()
    client.close()

    return json.loads(resposta)

# Testando chamadas remotas
print(chamar_rpc("soma", [10, 5]))
print(chamar_rpc("subtrai", [10, 5]))
print(chamar_rpc("multiplica", [10, 5]))