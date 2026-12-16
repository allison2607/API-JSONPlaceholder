
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_albums import (
    get_albums,
    get_album_by_id,
    post_album,
    update_album,
    delete_album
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


def _solicitar_id_album():
    while True:
        id_album = _solicitar_entero(
            'Ingrese ID del álbum [1-100]: '
        )

        if 1 <= id_album <= 100:
            return id_album

        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )

        if 1 <= id_usuario <= 10:
            return id_usuario

        print('El ID de usuario debe estar entre 1 y 10.')


def obtener_albums():
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)

    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']

    tabla_album.add_row([
        album['id'],
        album['userId'],
        album['title']
    ])

    print(tabla_album)


def crear_album():
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título del álbum: ')

    post_album(id_usuario, titulo)


def actualizar_album():
    id_album = _solicitar_id_album()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título del álbum: ')

    update_album(id_album, id_usuario, titulo)


def eliminar_album():
    id_album = _solicitar_id_album()
    delete_album(id_album)
