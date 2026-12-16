
import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_photos(tabla: PrettyTable):
    respuesta = requests.get(photos_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Id Album', 'Título', 'URL', 'Miniatura'
        ]

        tabla.max_width = {
            'Id': 10,
            'Id Album': 10,
            'Título': 30,
            'URL': 40,
            'Miniatura': 40
        }

        for photo in respuesta.json():
            tabla.add_row([
                photo['id'],
                photo['albumId'],
                photo['title'],
                photo['url'],
                photo['thumbnailUrl']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió fotografías.')
    else:
        print('No se pudieron obtener las fotografías.')

    return tabla


def get_photo_by_id(photo_id):
    respuesta = requests.get(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la fotografía {photo_id}.')
    else:
        print(f'No se pudo obtener la fotografía {photo_id}.')

    return None


def post_photo(albumId, title, url, thumbnailUrl):
    photo = {
        'albumId': albumId,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnailUrl
    }

    respuesta = requests.post(photos_url, json=photo)

    if _respuesta_exitosa(respuesta):
        print('Fotografía creada con éxito:')
        if respuesta.content:
            print(f'Info de la fotografía: {respuesta.json()}')
    else:
        print('No se pudo crear la fotografía.')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }

    respuesta = requests.put(
        f'{photos_url}/{photo_id}',
        json=photo
    )

    if _respuesta_exitosa(respuesta):
        print('Fotografía actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la fotografía: {respuesta.json()}')
    else:
        print('No se pudo actualizar la fotografía.')


def delete_photo(photo_id):
    respuesta = requests.delete(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Fotografía {photo_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la fotografía.')
