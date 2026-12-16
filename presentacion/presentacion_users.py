
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    get_users,
    get_usuario_by_id as buscar_usuario_por_id,
    post_user,
    update_user,
    delete_user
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


def _solicitar_id_user():
    while True:
        id_user = _solicitar_entero(
            'Ingrese ID del usuario [1-10]: '
        )

        if 1 <= id_user <= 10:
            return id_user

        print('El ID debe estar entre 1 y 10.')


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_user = _solicitar_id_user()
    user = buscar_usuario_por_id(id_user)

    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = [
        'Id', 'Nombre', 'Usuario', 'Correo',
        'Teléfono', 'Sitio web'
    ]

    tabla_user.add_row([
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        user['phone'],
        user['website']
    ])

    print(tabla_user)


def crear_user():
    nombre = _solicitar_texto('Nombre completo: ')
    usuario = _solicitar_texto('Nombre de usuario: ')
    correo = _solicitar_texto('Correo electrónico: ')
    telefono = _solicitar_texto('Teléfono: ')
    sitio_web = _solicitar_texto('Sitio web: ')

    post_user(nombre, usuario, correo, telefono, sitio_web)


def actualizar_user():
    id_user = _solicitar_id_user()
    nombre = _solicitar_texto('Nuevo nombre completo: ')
    usuario = _solicitar_texto('Nuevo nombre de usuario: ')
    correo = _solicitar_texto('Nuevo correo electrónico: ')
    telefono = _solicitar_texto('Nuevo teléfono: ')
    sitio_web = _solicitar_texto('Nuevo sitio web: ')

    update_user(
        id_user,
        nombre,
        usuario,
        correo,
        telefono,
        sitio_web
    )


def eliminar_user():
    id_user = _solicitar_id_user()
    delete_user(id_user)
