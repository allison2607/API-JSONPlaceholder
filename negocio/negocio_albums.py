
import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable):
    respuesta = requests.get(albums_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id usuario', 'titulo']
        tabla.max_width = {
            'Id': 10,
            'Id usuario': 10,
            'titulo':30
        }

        for album in respuesta.json():
            tabla.add_row([
                album['id'],
                album['userId'],
                album['title']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió albumes.')
    else:
        print('No se pudieron obtener los albumes.')

    return tabla


def get_album_by_id(album_id):
    respuesta = requests.get(f'{albums_url}/{album_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el album {album_id}.')
    else:
        print(f'No se pudo obtener el album {album_id}.')

    return None


def post_album(Userid,title):
    comment = {
        'Userid': Userid,
        'Title': title
    }

    respuesta = requests.post(albums_url, json=comment)

    if _respuesta_exitosa(respuesta):
        print('album creado con éxito:')
        if respuesta.content:
            print(f'Info del album: {respuesta.json()}')
    else:
        print('No se pudo crear el album.')


def update_album(album_id, UserId, title):
    comment = {
        'album_id': album_id,
        'UserId': UserId,
        'title': title
    }

    respuesta = requests.put(
        f'{albums_url}/{album_id}',
        json=comment
    )

    if _respuesta_exitosa(respuesta):
        print('Album actualizado con éxito:')
        if respuesta.content:
            print(f'Info del album: {respuesta.json()}')
    else:
        print('No se pudo actualizar el album.')


def delete_album(album_id):
    respuesta = requests.delete(f'{albums_url}/{album_id}')

    if _respuesta_exitosa(respuesta):
        print(f'album {album_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el album.')
