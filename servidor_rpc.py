from xmlrpc.server import SimpleXMLRPCServer

historial_imc = []

def calcular_imc(peso, altura):

    if peso <= 0 or altura <= 0:
        return {
            "error": "El peso y la altura deben ser mayores que cero."
        }

    imc = peso / (altura*altura)

    # Categoría
    if imc < 18.5:
        categoria = "Bajo peso"
    elif imc < 25:
        categoria = "Normal"
    elif imc < 30:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidad"

    resultado = {
        "imc": round(imc, 2),
        "categoria": categoria
    }

    historial_imc.append(resultado)

    return resultado


def historial():
    return "\n".join(map(str, historial_imc[-5:]))

server = SimpleXMLRPCServer(("localhost", 8080), allow_none=True)

server.register_function(calcular_imc, "calcular_imc")
server.register_function(historial, "historial")

print("Servidor RPC escuchando en puerto 8080")

server.serve_forever()