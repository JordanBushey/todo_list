import click
from datetime import datetime
import json


@click.group()
def cli():
    """ A simple todo list cli application """
    pass


@cli.command("add")
@click.argument("todo_text")
def add_todo(todo_text: str) -> None:
    dt = datetime.now()
    # Convert the datetime object to a string in a specific format
    dt_str = dt.strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open("todos.json", "r") as file:
            todo_list = json.loads(file.read())
    except:
        todo_list = []

    id_list = [todo["id"] for todo in todo_list]
    print(id_list)
    if id_list:
        new_id = max(id_list) + 1
    else:
        new_id = 0
    new_todo = {"id": new_id, "description": todo_text, "status": "todo", "created_at": dt_str, "updated_at": dt_str}

    todo_list.append(new_todo)
    print(todo_list)
    with open("todos.json", "w") as file:
        file.write(json.dumps(todo_list))


@cli.command("read")
@click.argument("status", default="all")
def read_todos(status: str) -> None:
    with open("todos.json") as file:
        todos = json.loads(file.read())
        print(status)
        if status == "all":
            for todo in todos:
                print(f"id: {todo['id']}, {todo['description']}, {todo['status']}")
        elif status == "done":
            for todo in todos:
                if todo["status"] == "done":
                    print(f"id: {todo['id']}, {todo['description']}, {todo['status']}")
        elif status == "todo":
            for todo in todos:
                if todo["status"] == "todo":
                    print(f"id: {todo['id']}, {todo['description']}, {todo['status']}")
        elif status == "in-progress":
            for todo in todos:
                if todo["status"] == "in-progress":
                    print(f"id: {todo['id']}, {todo['description']}, {todo['status']}")


@cli.command("mark-done")
@click.argument("id")
def mark_done(id: str) -> None:
    with open("todos.json") as file:
        todo_list = json.loads(file.read())
        for todo in todo_list:
            if int(id) == todo["id"]:
                todo.update({"status": "done"})
    with open("todos.json", "w") as file:
        file.write(json.dumps(todo_list))


@cli.command("mark-in-progress")
@click.argument("id")
def mark_in_progress(id: str) -> None:
    with open("todos.json") as file:
        todo_list = json.loads(file.read())
        for todo in todo_list:
            if int(id) == todo["id"]:
                todo.update({"status": "in-progress"})
    with open("todos.json", "w") as file:
        file.write(json.dumps(todo_list))


@cli.command("delete")
@click.argument("delete_id")
def delete_todo(delete_id: int) -> None:
    with open("todos.json") as file:
        todo_list = json.loads(file.read())
        for i, todo in enumerate(todo_list):
            if int(delete_id) == todo["id"]:
                todo_list.pop(i)

    with open("todos.json", "w") as file:
        file.write(json.dumps(todo_list))


@cli.command("update")
@click.argument("id")
@click.argument("todo_text")
def update_todo(id: str, todo_text: str) -> None:
    with open("todos.json") as file:
        todo_list = json.loads(file.read())
        for todo in todo_list:
            if int(id) == todo["id"]:
                dt = datetime.now()
                dt_str = dt.strftime("%Y-%m-%d %H:%M:%S")

                todo.update({"description": f"{todo_text}", "updated_at": dt_str})

    with open("todos.json", "w") as file:
        print(todo_list)
        file.write(json.dumps(todo_list))


if __name__ == "__main__":
    cli()
