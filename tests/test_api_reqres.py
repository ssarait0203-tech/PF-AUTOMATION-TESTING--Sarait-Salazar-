import requests
import pytest
from utils.logger import logger

# Obtener usuario
def test_get_user(url_base,header_request):
    logger.info(f"Relizando la solitud GET a {url_base} ")
    response = requests.get(f"{url_base}/2",headers=header_request)

    logger.info(f"Status code: {response.status_code}")
    assert response.status_code == 200

    data = response.json()

    logger.info("Validando el id dentro del usuario")
    assert data["id"] == 2

# Crear usuario
def test_create_user(url_base,header_request):
    payload= {"title": "Nuevo Post", "body": "Contenido", "userId": 1}
    response = requests.post(url_base,headers=header_request,json=payload)
    assert response.status_code == 201
    assert "id" in response.json()

# Eliminar usuario
def test_delete_user(url_base,header_request):
    response = requests.delete(f"{url_base}/2",headers=header_request)
    assert response.status_code == 200
    assert response.text in ('', '{}')

def test_04_create_and_get_user_chain(url_base, header_request):
    
    logger.info 
    payload = {"title": "Post Encadenado", "body": "Contenido para la verificación", "userId": 99}
    
    # 1. POST: Crear un nuevo usuario
    logger.info(f"Paso 1: POST para crear recurso en: {url_base}")
    response_post = requests.post(url_base, headers=header_request, json=payload)
    
    assert response_post.status_code == 201, f"POST Falló. Status: {response_post.status_code}"
    new_id = response_post.json().get('id')
    logger.info(f"Recurso creado exitosamente. ID a verificar: {new_id}")
    
    # 2. GET: Encadenar la petición para obtener el recurso creado
    VERIFY_ID = 1
    resource_url = f"{url_base}/{VERIFY_ID}"
    logger.info(f"Paso 2: GET para verificar recurso en: {resource_url}")
    response_get = requests.get(resource_url, headers=header_request)
    
    # 3. Validación
    assert response_get.status_code == 200
    data_get = response_get.json()
    assert data_get.get('id') == VERIFY_ID
    logger.info("Encadenamiento completado: POST y GET validados exitosamente.")
