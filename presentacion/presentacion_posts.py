
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_posts import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post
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


def _solicitar_id_post():
    while True:
        id_post = _solicitar_entero(
            'Ingrese ID de la publicación [1-100]: '
        )
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID de usuario debe estar entre 1 y 10.')


def obtener_posts():
    tabla_posts = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)

    if post is None:
        return

    tabla_post = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_post.field_names = [
        'Id', 'Id Usuario', 'Título', 'Contenido'
    ]
    tabla_post.add_row([
        post['id'],
        post['userId'],
        post['title'],
        post['body']
    ])
    print(tabla_post)


def crear_post():
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título de la publicación: ')
    contenido = _solicitar_texto('Contenido de la publicación: ')

    post_posts(id_usuario, titulo, contenido)


def actualizar_post():
    id_post = _solicitar_id_post()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título de la publicación: ')
    contenido = _solicitar_texto('Nuevo contenido de la publicación: ')

    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    id_post = _solicitar_id_post()
    delete_post(id_post)
