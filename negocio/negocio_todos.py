
import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_todos(tabla: PrettyTable):
    try:
        respuesta = requests.get(todos_url, timeout=10)
    except requests.RequestException:
        print('Error de conexión con la API.')
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Id Usuario', 'Título', 'Completado'
        ]
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 30,
            'Completado': 15
        }

        for todo in respuesta.json():
            tabla.add_row([
                todo['id'],
                todo['userId'],
                todo['title'],
                todo['completed']
            ])

    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        print('No se pudieron obtener las tareas.')

    return tabla


def get_todo_by_id(todo_id):
    try:
        respuesta = requests.get(
            f'{todos_url}/{todo_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        print(f'No se pudo obtener la tarea {todo_id}.')

    return None


def post_todo(userId, title, completed):
    todo = {
        'userId': userId,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.post(
            todos_url, json=todo, timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Tarea creada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print('No se pudo crear la tarea.')


def update_todo(todo_id, user_id, title, completed):
    todo = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.put(
            f'{todos_url}/{todo_id}',
            json=todo,
            timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print('Tarea actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print('No se pudo actualizar la tarea.')


def delete_todo(todo_id):
    try:
        respuesta = requests.delete(
            f'{todos_url}/{todo_id}', timeout=10
        )
    except requests.RequestException:
        print('Error de conexión con la API.')
        return

    if _respuesta_exitosa(respuesta):
        print(f'Tarea {todo_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la tarea.')
