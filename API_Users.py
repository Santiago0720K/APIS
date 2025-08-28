import requests

base_url = "https://jsonplaceholder.typicode.com"

# Endpoint GET : Consultar usuários
response_get = requests.get(f"{base_url}/users")
print("GET USERS")
print("Codigo de estado:", response_get.status_code)
print("Respuesta JSON:", response_get.json())


# Endpoint POST : Crear un nuevo usuário
new_user = {
    "name": "Santiago Martinez",
    "username": "SantiagoM",
    "email": "SantiagoM@example.com",
    "id": 11
}

response_post = requests.post(f"{base_url}/users", json=new_user)
print("\n POST USERS")
print("Codigo de estado:", response_post.status_code)
print("Respuesta JSON:", response_post.json())


# Endpoint PUT : Modificar un usuário
update_user = {
    "name": "jaider Martinez",
    "username": "jaideroM",
    "email": "jaiderM@example.com",
    "id": 11
}

response_put = requests.put(f"{base_url}/users/5", json=update_user)
print("\n PUT USERS")
print("Codigo de estado:", response_put.status_code)
print("Respuesta JSON:", response_put.json())


# Endpoint DELETE : Eliminar um usuário
response_delete = requests.delete(f"{base_url}/users/1")
print("\n DELETE /users/1")
print("Codigo de estado:", response_delete.status_code) 
print("Respuesta JSON:", response_delete.json())