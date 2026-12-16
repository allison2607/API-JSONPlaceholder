
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    get_users,
    get_usuario_by_id,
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


def get_usuario_by_id():
    while True:
        id_user = _solicitar_entero('Ingrese ID del usuario [1-10]: ')

        if 1 <= id_user <= 10:
            return id_user

        print('El ID debe estar entre 1 y 10.')


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_user = get_usuario_by_id()
    user = get_usuario_by_id(id_user)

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
    usuario = input('Nombre de usuario: ')
    correo = input('Correo electrónico: ')
    telefono = input('Teléfono: ')
    sitio_web = input('Sitio web: ')

    post_user(usuario, correo, telefono, sitio_web)


def actualizar_user():
    id_user = get_usuario_by_id()
    usuario = input('Nuevo nombre de usuario: ')
    correo = input('Nuevo correo electrónico: ')
    telefono = input('Nuevo teléfono: ')
    sitio_web = input('Nuevo sitio web: ')

    update_user(
        id_user,
        usuario,
        correo,
        telefono,
        sitio_web
    )


def eliminar_user():
    id_user = get_usuario_by_id()
    delete_user(id_user)
