#pruebas de api -- api key: cada user tiene la suya {"data":{},"suport":{}}

import requests


def test_get_usuario(base_url,api_headers):

    #almaceno la solicitud en variable
    response = requests.get(f"{base_url}/users/2",headers=api_headers)

# niveles de validaciones de api:
    # nivel 1: estado
    codigo = response.status_code
    assert codigo == 200
    
    # nivel 2:headers
    assert "application/json" in response.headers["Content-Type"]

    # nivel 3:estructura --valida si es json y su contenido es un diccionario
    data = response.json()

    assert isinstance(data, dict)
    #valida si tiene una clave data
    assert "data" in data
    assert isinstance(data["data"],dict)
    assert "id" in data["data"]
    assert "email" in data["data"]
    assert "first_name" in data["data"]
    assert "last_name" in data["data"]
    
    # nivel 4: contenido --de integridad de los datos
    assert data["data"]["id"] == 2
    assert data["data"]["email"] == "janet.weaver@reqres.in"
    
    # nivel 5: tiempo de respuesta
    assert response.elapsed.total_seconds() <2 

#mock
def test_crear_usuario(base_url,api_headers):

    usuario = {
        "email":"jalvarez@reqres.in",
        "first_name":"Julian",
        "last_name":"Alvarez"
    }

    response = requests.post(f"{base_url}/users/",headers=api_headers, json=usuario)
    #print(response.json())
    
    # nivel 1: estado
    assert response.status_code == 201

    # nivel 2: headers
    assert "application/json" in response.headers["Content-Type"]

    # nivel 3: estructura
    data = response.json()
    assert "email" in data
    assert "first_name" in data
    assert "last_name" in data
    assert "id" in data

   # nivel 4: contenido
    assert data["email"] == usuario["email"]   
    assert data["first_name"] == usuario["first_name"]
    assert data["last_name"] == usuario["last_name"]

   # nivel 5: tiempo de respuesta
    assert response.elapsed.total_seconds() <2 

   # nivel 6: eliminar contenido --verif con status code 204
   #assert "application/json" not in response.headers["Content-Type",""]#assert len(response.content) == 0

def test_eliminar_usuario(base_url,api_headers):
    url = f"{base_url}/users/2"
    response = requests.delete(url,headers=api_headers)

    # nivel 1: codigo de estado
    assert response.status_code == 204
    # nivel 2: encabezados 
    assert "Content-Type" not in response.headers
    # nivel 3 y 4: estructura y contenido -- aseguro que el paquete tiene 0 byte o len(response.content) == 0
    assert response.content == b""
    # nivel 5: tiempo de respuesta -- menor a 2 pasa la prueba
    assert response.elapsed.total_seconds() <2

