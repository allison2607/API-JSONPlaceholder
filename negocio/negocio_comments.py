
import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable):
    try:
        respuesta = requests.get(comments_url, timeout=10)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Id Post', 'Nombre', 'Correo', 'Comentario'
        ]

        tabla.max_width = {
            'Id': 10,
            'Id Post': 10,
            'Nombre': 30,
            'Correo': 30,
            'Comentario': 50
        }

        for comment in respuesta.json():
            tabla.add_row([
                comment['id'],
                comment['postId'],
                comment['name'],
                comment['email'],
                comment['body']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        print('No se pudieron obtener los comentarios.')

    return tabla


def get_comment_by_id(comment_id):
    try:
        respuesta = requests.get(
            f'{comments_url}/{comment_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el comentario {comment_id}.')
    else:
        print(f'No se pudo obtener el comentario {comment_id}.')

    return None


def post_comment(postId, name, email, body):
    comment = {
        'postId': postId,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.post(
            comments_url, json=comment, timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario creado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print('No se pudo crear el comentario.')


def update_comment(comment_id, post_id, name, email, body):
    comment = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{comments_url}/{comment_id}',
            json=comment,
            timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el comentario.')


def delete_comment(comment_id):
    try:
        respuesta = requests.delete(
            f'{comments_url}/{comment_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Comentario {comment_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el comentario.')
