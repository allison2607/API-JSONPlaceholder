
import requests
from prettytable import PrettyTable

from auxiliares.urls import posts_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_posts(tabla: PrettyTable):
    try:
        respuesta = requests.get(posts_url, timeout=10)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Id Usuario', 'Título', 'Contenido'
        ]
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 30,
            'Contenido': 100
        }

        for post in respuesta.json():
            tabla.add_row([
                post['id'],
                post['userId'],
                post['title'],
                post['body']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió publicaciones.')
    else:
        print('No se pudieron obtener las publicaciones.')

    return tabla


def get_post_by_id(post_id):
    try:
        respuesta = requests.get(
            f'{posts_url}/{post_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la publicación {post_id}.')
    else:
        print(f'No se pudo obtener la publicación {post_id}.')

    return None


def post_posts(userId, title, body):
    post = {
        'userId': userId,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.post(
            posts_url, json=post, timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Publicación creada con éxito:')
        if respuesta.content:
            print(f'Info de la publicación: {respuesta.json()}')
    else:
        print('No se pudo crear la publicación.')


def update_post(post_id, user_id, title, body):
    post = {
        'userId': user_id,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{posts_url}/{post_id}',
            json=post,
            timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Publicación actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la publicación: {respuesta.json()}')
    else:
        print('No se pudo actualizar la publicación.')


def delete_post(post_id):
    try:
        respuesta = requests.delete(
            f'{posts_url}/{post_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Publicación {post_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la publicación.')
