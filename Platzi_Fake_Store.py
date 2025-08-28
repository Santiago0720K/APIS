import requests
import json

# URL base de la API
BASE_URL = "https://api.escuelajs.co/api/v1/"

def mostrar_menu():
    """Muestra el menú principal de opciones"""
    print("\n" + "="*50)
    print("    PLATZI FAKE STORE - API MANAGER")
    print("="*50)
    print("1. 📋 Consultar todos los productos (GET)")
    print("2. 🔍 Consultar producto por ID (GET)")
    print("3. ➕ Crear nuevo producto (POST)")
    print("4. ✏️  Actualizar producto (PUT)")
    print("5. 🗑️  Eliminar producto (DELETE)")
    print("6. 📂 Consultar categorías (GET)")
    print("7. 👥 Consultar usuarios (GET)")
    print("0. ❌ Salir")
    print("="*50)

def obtener_todos_productos():
    """Función GET: Consultar todos los productos"""
    try:
        print("\n🔄 Consultando todos los productos...")
        response = requests.get(f"{BASE_URL}products/")
        
        if response.status_code == 200:
            productos = response.json()
            print(f"✅ Código de Estado: {response.status_code}")
            print(f"📦 Total de productos encontrados: {len(productos)}")
            
            # Mostrar solo los primeros 5 productos para no saturar la consola
            print("\n📋 Primeros 5 productos:")
            for i, producto in enumerate(productos[:5]):
                print(f"{i+1}. {producto.get('title', 'Sin título')} - ${producto.get('price', 0)}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def obtener_producto_por_id():
    """Función GET: Consultar producto por ID específico"""
    try:
        product_id = input("🔍 Ingresa el ID del producto: ")
        
        if not product_id.isdigit():
            print("❌ Por favor ingresa un ID válido (número)")
            return
            
        print(f"\n🔄 Consultando producto con ID: {product_id}...")
        response = requests.get(f"{BASE_URL}products/{product_id}")
        
        if response.status_code == 200:
            producto = response.json()
            print(f"✅ Código de Estado: {response.status_code}")
            print(f"📦 Producto encontrado:")
            print(f"   - ID: {producto.get('id')}")
            print(f"   - Título: {producto.get('title')}")
            print(f"   - Precio: ${producto.get('price')}")
            print(f"   - Descripción: {producto.get('description')}")
            print(f"   - Categoría ID: {producto.get('category', {}).get('id', 'N/A')}")
        else:
            print(f"❌ Producto no encontrado. Código de Estado: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def crear_producto():
    """Función POST: Crear un nuevo producto"""
    try:
        print("\n➕ Crear nuevo producto")
        print("-" * 30)
        
        title = input("📝 Título del producto: ").strip()
        if not title:
            print("❌ El título no puede estar vacío")
            return
            
        try:
            price = float(input("💰 Precio del producto: $"))
            if price < 0:
                print("❌ El precio debe ser mayor a 0")
                return
        except ValueError:
            print("❌ Por favor ingresa un precio válido")
            return
            
        description = input("📄 Descripción del producto: ").strip()
        
        try:
            category_id = int(input("🏷️  ID de categoría (1-5): "))
            if category_id < 1 or category_id > 5:
                print("❌ La categoría debe estar entre 1 y 5")
                return
        except ValueError:
            print("❌ Por favor ingresa un ID de categoría válido")
            return
            
        image_url = input("🖼️  URL de imagen (opcional): ").strip()
        if not image_url:
            image_url = "https://placeimg.com/640/480/any"
        
        nuevo_producto = {
            "title": title,
            "price": price,
            "description": description,
            "categoryId": category_id,
            "images": [image_url]
        }
        
        print("\n🔄 Creando producto...")
        response = requests.post(f"{BASE_URL}products/", json=nuevo_producto)
        
        if response.status_code == 201:
            producto_creado = response.json()
            print(f"✅ Producto creado exitosamente!")
            print(f"📦 ID del nuevo producto: {producto_creado.get('id')}")
            print(f"📝 Título: {producto_creado.get('title')}")
            print(f"💰 Precio: ${producto_creado.get('price')}")
        else:
            print(f"❌ Error al crear producto. Código: {response.status_code}")
            print(f"Respuesta: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def actualizar_producto():
    """Función PUT: Actualizar un producto existente"""
    try:
        product_id = input("✏️  Ingresa el ID del producto a actualizar: ")
        
        if not product_id.isdigit():
            print("❌ Por favor ingresa un ID válido")
            return
        
        # Primero verificar si el producto existe
        print(f"🔍 Verificando producto con ID: {product_id}...")
        check_response = requests.get(f"{BASE_URL}products/{product_id}")
        
        if check_response.status_code != 200:
            print(f"❌ Producto con ID {product_id} no encontrado")
            return
            
        producto_actual = check_response.json()
        print(f"📦 Producto actual: {producto_actual.get('title')} - ${producto_actual.get('price')}")
        
        print("\n✏️  Ingresa los nuevos datos (presiona Enter para mantener el valor actual):")
        
        # Obtener nuevos datos
        title = input(f"📝 Nuevo título [{producto_actual.get('title')}]: ").strip()
        if not title:
            title = producto_actual.get('title')
            
        price_input = input(f"💰 Nuevo precio [${producto_actual.get('price')}]: ").strip()
        if price_input:
            try:
                price = float(price_input)
                if price < 0:
                    print("❌ El precio debe ser mayor a 0, manteniendo precio actual")
                    price = producto_actual.get('price')
            except ValueError:
                print("❌ Precio inválido, manteniendo precio actual")
                price = producto_actual.get('price')
        else:
            price = producto_actual.get('price')
            
        description = input(f"📄 Nueva descripción [{producto_actual.get('description')}]: ").strip()
        if not description:
            description = producto_actual.get('description')
            
        image_url = input(f"🖼️  Nueva URL de imagen: ").strip()
        if not image_url:
            image_url = producto_actual.get('images', ['https://placeimg.com/640/480/any'])[0]
        
        producto_actualizado = {
            "title": title,
            "price": price,
            "description": description,
            "images": [image_url]
        }
        
        print("\n🔄 Actualizando producto...")
        response = requests.put(f"{BASE_URL}products/{product_id}", json=producto_actualizado)
        
        if response.status_code == 200:
            producto_result = response.json()
            print(f"✅ Producto actualizado exitosamente!")
            print(f"📦 ID: {producto_result.get('id')}")
            print(f"📝 Nuevo título: {producto_result.get('title')}")
            print(f"💰 Nuevo precio: ${producto_result.get('price')}")
        else:
            print(f"❌ Error al actualizar producto. Código: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def eliminar_producto():
    """Función DELETE: Eliminar un producto"""
    try:
        product_id = input("🗑️  Ingresa el ID del producto a eliminar: ")
        
        if not product_id.isdigit():
            print("❌ Por favor ingresa un ID válido")
            return
        
        # Verificar si el producto existe antes de eliminar
        print(f"🔍 Verificando producto con ID: {product_id}...")
        check_response = requests.get(f"{BASE_URL}products/{product_id}")
        
        if check_response.status_code != 200:
            print(f"❌ Producto con ID {product_id} no encontrado")
            return
            
        producto = check_response.json()
        print(f"📦 Producto encontrado: {producto.get('title')} - ${producto.get('price')}")
        
        confirmacion = input("⚠️  ¿Estás seguro de eliminar este producto? (s/n): ").lower()
        
        if confirmacion != 's':
            print("❌ Operación cancelada")
            return
        
        print("\n🔄 Eliminando producto...")
        response = requests.delete(f"{BASE_URL}products/{product_id}")
        
        if response.status_code == 200:
            print("✅ Producto eliminado exitosamente!")
            print(f"🗑️  Respuesta: {response.json()}")
        else:
            print(f"❌ Error al eliminar producto. Código: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def obtener_categorias():
    """Función GET: Consultar todas las categorías"""
    try:
        print("\n🔄 Consultando categorías...")
        response = requests.get(f"{BASE_URL}categories/")
        
        if response.status_code == 200:
            categorias = response.json()
            print(f"✅ Código de Estado: {response.status_code}")
            print(f"📂 Total de categorías: {len(categorias)}")
            print("\n📋 Categorías disponibles:")
            for categoria in categorias:
                print(f"   - ID: {categoria.get('id')} | Nombre: {categoria.get('name')}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def obtener_usuarios():
    """Función GET: Consultar todos los usuarios"""
    try:
        print("\n🔄 Consultando usuarios...")
        response = requests.get(f"{BASE_URL}users/")
        
        if response.status_code == 200:
            usuarios = response.json()
            print(f"✅ Código de Estado: {response.status_code}")
            print(f"👥 Total de usuarios: {len(usuarios)}")
            print("\n📋 Primeros 5 usuarios:")
            for i, usuario in enumerate(usuarios[:5]):
                print(f"{i+1}. {usuario.get('name', 'Sin nombre')} - {usuario.get('email', 'Sin email')}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")

def main():
    """Función principal que controla el menú"""
    print("🚀 Bienvenido al API Platzi Fake Store ADSO 💻😼 ")
    
    opciones = {
        '1': obtener_todos_productos,
        '2': obtener_producto_por_id,
        '3': crear_producto,
        '4': actualizar_producto,
        '5': eliminar_producto,
        '6': obtener_categorias,
        '7': obtener_usuarios
    }
    
    while True:
        mostrar_menu()
        opcion = input("\n🎯 Selecciona una opción (0-7): ").strip()
        
        if opcion == '0':
            print("\n👋 ¡Gracias por usar el API Manager!")
            print("🚀 ¡Hasta la próxima!")
            break
        elif opcion in opciones:
            try:
                opciones[opcion]()
                input("\n📱 Presiona Enter para continuar...")
            except KeyboardInterrupt:
                print("\n\n⚠️  Operación cancelada por el usuario")
        else:
            print("❌ Opción inválida. Por favor selecciona un número del 0 al 7")

if __name__ == "__main__":
    main()