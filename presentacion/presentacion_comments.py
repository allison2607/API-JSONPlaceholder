
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_comments import (
    get_comments,
    get_comment_by_id,
    post_comment,
    update_comment,
    delete_comment
)


def solicitar_entero(mensaje):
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


def _solicitar_id_comment():
    while True:
        id_comment = solicitar_entero(
            'Ingrese ID del comentario [1-500]: '
        )
        if 1 <= id_comment <= 500:
            return id_comment
        print('El ID del comentario debe estar entre 1 y 500.')


def _solicitar_id_post():
    while True:
        id_post = solicitar_entero(
            'Ingrese ID de la publicación [1-100]: '
        )
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def obtener_comments():
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)

    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = [
        'Id', 'Id Post', 'Nombre', 'Correo', 'Comentario'
    ]

    tabla_comment.add_row([
        comment['id'],
        comment['postId'],
        comment['name'],
        comment['email'],
        comment['body']
    ])

    print(tabla_comment)


def crear_comment():
    id_post = _solicitar_id_post()
    nombre = _solicitar_texto('Nombre del comentario: ')
    correo = _solicitar_texto('Correo electrónico: ')
    contenido = _solicitar_texto('Contenido del comentario: ')

    post_comment(id_post, nombre, correo, contenido)


def actualizar_comment():
    id_comment = _solicitar_id_comment()
    id_post = _solicitar_id_post()
    nombre = _solicitar_texto('Nuevo nombre: ')
    correo = _solicitar_texto('Nuevo correo electrónico: ')
    contenido = _solicitar_texto('Nuevo contenido: ')

    update_comment(
        id_comment,
        id_post,
        nombre,
        correo,
        contenido
    )


def eliminar_comment():
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
