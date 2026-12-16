
import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    try:
        respuesta = requests.get(users_url, timeout=10)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Nombre', 'Usuario', 'Correo', 'Teléfono'
        ]

        tabla.max_width = {
            'Id': 5,
            'Nombre': 25,
            'Usuario': 20,
            'Correo': 30,
            'Teléfono': 20
        }

        for user in respuesta.json():
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                user['phone']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_usuario_by_id(user_id):
    try:
        respuesta = requests.get(
            f'{users_url}/{user_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_user(name, username, email, phone, website):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website
    }

    try:
        respuesta = requests.post(
            users_url, json=user, timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, phone, website):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website
    }

    try:
        respuesta = requests.put(
            f'{users_url}/{user_id}',
            json=user,
            timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    try:
        respuesta = requests.delete(
            f'{users_url}/{user_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')
