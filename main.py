from datetime import datetime
from colorama import init as colorama_init, Fore, Style
from id_generator import id_generator
from print_functions import print_error, print_success, input_prompt
from classes import NoteUser

colorama_init(autoreset=True)

note_list = []
note_file = "notes.txt"
note_id_gen = id_generator()
users_list = []

welcome_banner = """
╦ ╦┌─┐┬  ┌─┐┬┌┐┌┌─┐  ╔╗ ┌─┐┌┬┐
╠═╣├┤ │  ├─┘│││││ ┬  ╠╩╗│ │ │ 
╩ ╩└─┘┴─┘┴  ┴┘└┘└─┘  ╚═╝└─┘ ┴ 
"""

commands = """
1) exit - to exit the app
2) add_note - to add new note
3) print_note [i] - to print note number i
4) print_all - to print all notes
5) help - to print this menu 
"""


def add_new_note(note_text, current_user: NoteUser) -> bool:
    note_creation_date = datetime.today()
    next_id = note_id_gen()
    note_list.append({"text": note_text, "creation_date": note_creation_date, "id": next_id})
    current_user.notes_ids.append(next_id)
    return True

def print_note(index: int, current_user: NoteUser):
    note = note_list[index]
    if note["id"] not in current_user.notes_ids:
        print_error("User cannot access this note")
        return
    formatted_creation_date = note["creation_date"].strftime("%d.%m.%Y %H:%M")   
    print(f"{note['id']}: {note['text']} - Created on: {formatted_creation_date}")

def print_all_notes(current_user: NoteUser):
    for note_index in range(len(note_list)):
        print_note(note_index, current_user)

def find_top_nte_id(notes: list[dict]) -> int:
    return max([note["id"] for note in notes], default=0)

def save_notes():
    with open(note_file, "w", encoding="utf-8") as file:
        for note in note_list:
            file.write(f"{note['id']};{note['text']};{note['creation_date']}\n")

def read_notes() -> list[dict]:
    note_list = []
    with open(note_file) as file:
        for line in file:
            id, text, date = line.strip().split(";")
            creation_date = datetime.strptime(date, "%Y-%m-%d %H:%M:%S.%f")
            note_list.append({"text": text, "creation_date": creation_date, "id": int(id)})
    return note_list

def init():

    global note_list
    note_list = read_notes()

    max_note_id = find_top_nte_id(note_list)

    global note_id_gen
    note_id_gen = id_generator(max_note_id)
    
    print(welcome_banner)
    print(Fore.BLUE + "Hello and welcome in our app!\n" + Style.RESET_ALL)
    print(commands)

def find_user_by_login(login: str) -> NoteUser | None:
    note_user = None
    for user in users_list:
        if user.login == login:
            note_user = user
    return note_user

def get_user() -> NoteUser:
    user_login = input_prompt("Please enter your username: ")
    found_user = find_user_by_login(user_login)
    if not found_user:
        print_error("User not found")
        found_user = NoteUser(user_login)
        users_list.append(found_user)
        print_success("User created")
    return found_user

def main():
    current_user = get_user()
    while True:    

        cmd, *args = input_prompt("Please enter a command (type 'exit' when finish): ").strip().split(" ")

        match cmd:

            case "exit":    
                print("\nGoodbye!\n")
                print(Fore.BLUE + "Saving notes..." + Style.RESET_ALL)
                save_notes()
                break
            case "help":
                print(commands)
            case "add_note":
                text = input_prompt("Please enter note text: ")
                if add_new_note(text, current_user):
                    print_success("New note successfully added!")
                else:
                    print_error("Oops.. something get wrong. Can't add new note.")
            case "print_note":
                if len(args) == 0:
                    print_error("Please enter a note number" )
                    continue    
                index = int(args[0]) - 1
                if index < 0 or index >= len(note_list):
                    print_error("Please enter a valid note number")
                    continue
                print_note(index, current_user)            
            case "print_all":
                print_all_notes(current_user)
            case _:
                print_error("Invalid command. Please enter 'help' to see all available commands.")

init()
main()
