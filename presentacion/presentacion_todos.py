
from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_todos import (
    get_todos,
    get_todo_by_id,
    post_todo,
    update_todo,
    delete_todo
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


def _solicitar_id_todo():
    while True:
        id_todo = _solicitar_entero(
            'Ingrese ID de la tarea [1-200]: '
        )
        if 1 <= id_todo <= 200:
            return id_todo

        print('El ID de la tarea debe estar entre 1 y 200.')


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )
        if 1 <= id_usuario <= 10:
            return id_usuario

        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_completado():
    while True:
        completado = input(
            '¿La tarea está completada? (si/no): '
        ).strip().lower()

        if completado == 'si':
            return True
        elif completado == 'no':
            return False
        else:
            print('Ingrese si o no.')


def obtener_todos():
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)

    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = [
        'Id', 'Id Usuario', 'Título', 'Completado'
    ]
    tabla_todo.add_row([
        todo['id'],
        todo['userId'],
        todo['title'],
        todo['completed']
    ])

    print(tabla_todo)


def crear_todo():
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título de la tarea: ')
    completado = _solicitar_completado()

    post_todo(id_usuario, titulo, completado)


def actualizar_todo():
    id_todo = _solicitar_id_todo()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título de la tarea: ')
    completado = _solicitar_completado()

    update_todo(id_todo, id_usuario, titulo, completado)


def eliminar_todo():
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)
