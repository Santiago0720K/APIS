import requests

# URL base de la API
URL_DISTANCIA = "https://airportgap.com/api/airports/distance"
URL_AEROPUERTO = "https://airportgap.com/api/airports/"

print("==========💻 BIENVENIDO a airportgap ADSO ✈️ =================")

nombre_usuario = input("😼 Por favor ingresa tu nombre: ")
print(f"Hola {nombre_usuario} Bienvenido💙")

# Pedimos los códigos IATA
aeropuerto_origen = input("🟢 Por favor ingresa el código IATA del aeropuerto de origen: ").upper()
aeropuerto_destino = input("🔵 Por favor ingresa el código IATA del aeropuerto de destino: ").upper()

# Crear el JSON con los datos del usuario
datos = {
    "from": aeropuerto_origen,
    "to": aeropuerto_destino
}

# Hacemos la solicitud POST con JSON
respuesta = requests.post(URL_DISTANCIA, json=datos)

# Si la respuesta es exitosa
if respuesta.status_code == 200:
    data = respuesta.json()
    distancia_km = data.get("data", {}).get("attributes", {}).get("kilometers", None)

    if distancia_km:
        print(f"\n La Distancia entre {aeropuerto_origen} y {aeropuerto_destino}: {distancia_km} km")
    else:
        print("⚠️ No se pudo obtener la distancia.") 

# Función para obtener la información del aeropuerto
def obtener_aeropuerto(codigo):
    url = f"{URL_AEROPUERTO}{codigo}"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json().get("data", {}).get("attributes", {})
        return {
            "name": data.get("name", "Desconocido"),
            "city": data.get("city", "Desconocida"),
            "country": data.get("country", "Desconocido"),
            "iata": data.get("iata", codigo)
        }
    else:
        return None

# Obtener información de origen y destino
info_origen = obtener_aeropuerto(aeropuerto_origen)
info_destino = obtener_aeropuerto(aeropuerto_destino)

# Mostrar información de los aeropuertos
if info_origen and info_destino:
    print("\n📍 Información del Aeropuerto Origen:")
    print(f"   • Nombre: {info_origen['name']}")
    print(f"   • Ciudad: {info_origen['city']}")
    print(f"   • País: {info_origen['country']}")
    print(f"   • Código IATA: {info_origen['iata']}")

    print("\n📍 Información del Aeropuerto Destino:")
    print(f"   • Nombre: {info_destino['name']}")
    print(f"   • Ciudad: {info_destino['city']}")
    print(f"   • País: {info_destino['country']}")
    print(f"   • Código IATA: {info_destino['iata']}")