
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()

        if texto:
            return texto

        print('Este campo no puede estar vacío.')


def _solicitar_id_photo():
    while True:
        id_photo = _solicitar_entero(
            'Ingrese ID de la foto [1-5000]: '
        )
        if 1 <= id_photo <= 5000:
            return id_photo

        print('El ID de la foto debe estar entre 1 y 5000.')


def _solicitar_id_album():
    while True:
        id_album = _solicitar_entero(
            'Ingrese ID del álbum [1-100]: '
        )
        if 1 <= id_album <= 100:
            return id_album

        print('El ID del álbum debe estar entre 1 y 100.')


def obtener_photos():
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)

    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = [
        'Id', 'Id Album', 'Título', 'URL', 'Miniatura'
    ]

    tabla_photo.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ])

    print(tabla_photo)


def crear_photo():
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Título de la foto: ')
    url = _solicitar_texto('URL de la foto: ')
    miniatura = _solicitar_texto('URL de la miniatura: ')

    post_photo(id_album, titulo, url, miniatura)


def actualizar_photo():
    id_photo = _solicitar_id_photo()
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Nuevo título de la foto: ')
    url = _solicitar_texto('Nueva URL de la foto: ')
    miniatura = _solicitar_texto('Nueva URL de la miniatura: ')

    update_photo(id_photo, id_album, titulo, url, miniatura)


def eliminar_photo():
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)
