from functions import get_todos, write_todos
import time

now = time.strftime("%b %d, %Y %H:%M:%S")
print("It is", now)
while True:

    # Get user input and strip space chars from it
    user_action = input("Type add,show,edit,complete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:]

        todos = get_todos()

        todos.append(todo + "\n")

        write_todos(todos)

    elif user_action.startswith("show"):

        for index,item in enumerate(todos):
            item = item.title()
            item = item.strip("\n")
            index = index + 1
            print(f"{index}-{item}")
    elif user_action.startswith("edit"):
        try:
             number = int(user_action[4:])
             print(number)
             number = number - 1

             todos = get_todos()
             new_todo = input("Enter new todo: ")
             todos[number] = new_todo + "\n"

             write_todos(todos)

        except ValueError:
            print("Your command is not valid")
            continue

    elif user_action.startswith("complete"):
        try:
              number = int(user_action[9:])

              todos = get_todos()

              todos.pop(number-1)
              print(f"{number}. Todo has removed from todos.New todos are:")
              for index, item in enumerate(todos):
                  item = item.title()
                  item = item.strip("\n")
                  index = index + 1
                  print(f"{index}-{item}")

                  write_todos(todos)
        except IndexError:
            print("There is no item with that number")
            continue
    elif "exit" in user_action:
        break
    else:
        print("Command is not valid")
print("Bye!")
