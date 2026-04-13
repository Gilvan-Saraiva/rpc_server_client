import socket
import json

# Funções disponíveis remotamente
def soma(a, b):
    return a + b

def subtrai(a, b):
    return a - b

def multiplica(a, b):
    return a * b

# Mapeamento de funções
funcoes = {
    "soma": soma,
    "subtrai": subtrai,
    "multiplica": multiplica
}

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Servidor RPC rodando em {HOST}:{PORT}")

while True:
    conn, addr = server.accept()
    print(f"Conectado por {addr}")

    data = conn.recv(1024).decode()
    if not data:
        conn.close()
        continue

    requisicao = json.loads(data)

    nome_funcao = requisicao["funcao"]
    args = requisicao["args"]

    try:
        resultado = funcoes[nome_funcao](*args)
        resposta = {"resultado": resultado}
    except Exception as e:
        resposta = {"erro": str(e)}

    conn.send(json.dumps(resposta).encode())
    conn.close()