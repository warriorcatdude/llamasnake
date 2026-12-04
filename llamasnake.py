from openai import OpenAI
import json
import os

# fun colours!
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
RESET = "\033[0m"

# clears terminal.
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

# shows chats.
def show_chats():
    files = os.listdir(storage_folder)
    if files:
        print(f"{YELLOW}saved chats: {', '.join(files)}{RESET}")
    else:
        print(f"{YELLOW}no saved chats yet.{RESET}")

# prints old messages.
def print_olds(messages):
    if not messages:
        return
    for msg in messages:
        if msg["role"] == "user":
            print(f"{BOLD}ask the clanker:{RESET} {msg['content']}\n")
        elif msg["role"] == "assistant":
            print(f"{GREEN}{BOLD}clanker: {RESET}{GREEN}{msg['content']}{RESET}\n")

# makes the data folder.
storage_folder = "llama-data"
os.makedirs(storage_folder, exist_ok=True)

# connects to ollama.
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

# chat switching.
show_chats()
clankerchat = input(f"\n{CYAN}{BOLD}please choose a chat file: {RESET}{CYAN}")
if not clankerchat:
    clankerchat = "chat"
storage_path = os.path.join(storage_folder, clankerchat)

# model switching.
model_path = os.path.join(storage_folder, "model.txt")
if os.path.exists(model_path):
    with open(model_path, "r", encoding="utf-8") as file:
        ollamamodel = file.read().strip()
else:
    print("please make the file 'model.txt', containing the ai model.\nusing 'llama3.1:latest'.")
    ollamamodel = "llama3.1:latest"
    

# for saving to "chat.txt" later.
messages2 = []

# menu. (WIP)
def menu():
    global messages2
    global storage_path

    # makes menu.
    clear_terminal()
    print(f"{CYAN}{BOLD}1) reset clanker memory")
    print(f"2) delete chat")
    print(f"3) change chats")
    print(f"4) leave llamasnake{RESET}")
    choice_menu = input(f"{YELLOW}{BOLD}>>{RESET}{YELLOW} ")

    # fallback.
    if not choice_menu:
            print_olds(messages2)

    # exit code.
    elif choice_menu == "4":
        try:
            with open(storage_path, "w", encoding="utf-8") as file:
                    json.dump(messages2, file, indent=2)
        except (FileNotFoundError):
            print(f"{YELLOW}{BOLD}no file{RESET}")

        exit()

    # clears clanker memory.
    elif choice_menu == "1":            
        if os.path.exists(storage_path):
            os.remove(storage_path)

        print(f"{YELLOW}{BOLD}removed search history!!{RESET}\n")
        messages2 = []

        print_olds(messages2)

    # deletes chats.
    elif choice_menu == "2":
        show_chats()
        file2delete = input(f"{YELLOW}{BOLD}chat to delete: {RESET}{YELLOW} ")

        delete_path = os.path.join(storage_folder, file2delete)

        if os.path.exists(delete_path):
            os.remove(delete_path)

        print_olds(messages2)

    # for changing chats.
    elif choice_menu == "3":
        with open(storage_path, "w", encoding="utf-8") as file:
            json.dump(messages2, file, indent=2)
        show_chats()
        clankerchat = input(f"{CYAN}{BOLD}please choose a chat file: {RESET}{CYAN}")
        if not clankerchat:
            clankerchat = "chat"
        storage_path = os.path.join(storage_folder, clankerchat)
            
        try:
            with open(storage_path, "r", encoding="utf-8") as file:
                messages2 = json.load(file)
                print_olds(messages2)
        except (FileNotFoundError, json.JSONDecodeError):
            messages2 = []


        
    

    





# resets chat.    
def opr_reset():
    if os.path.exists(storage_path):
        os.remove(storage_path)
        print(storage_path)
    print(f"{YELLOW}{BOLD}removed search history!!{RESET}\n")
    messages2 = []
    


# attempts to load the chat.
try:
    with open(storage_path, "r", encoding="utf-8") as file:
      messages2 = json.load(file)
      print_olds(messages2)
except (FileNotFoundError, json.JSONDecodeError):
    messages2 = []

# begins main loop.
try:
    while True:

        # for user prompt.
        usrmsg = input(f"{RESET}{BOLD}ask the clanker:{RESET} ")
        print("")

        # exit detection 1.
        if not usrmsg or usrmsg == "/exit":
        
#            with open(clankerchat, "w", encoding="utf-8") as file:
#                json.dump(messages2, file, indent=2)
                
            break

        # for reseting the chat.
        elif usrmsg == "/reset":
            if os.path.exists(storage_path):
                os.remove(storage_path)
                menu()
                
            print(f"{YELLOW}{BOLD}removed search history!!{RESET}\n")
            messages2 = []
            continue

        # chat switching.
        elif usrmsg == "/changechat":

            with open(storage_path, "w", encoding="utf-8") as file:
                json.dump(messages2, file, indent=2)
            show_chats()
            clankerchat = input(f"{CYAN}{BOLD}please choose a chat file: {RESET}{CYAN}")
            if not clankerchat:
                clankerchat = "chat"
            storage_path = os.path.join(storage_folder, clankerchat)
            
            try:
                with open(storage_path, "r", encoding="utf-8") as file:
                  messages2 = json.load(file)
                  print_olds(messages2)
            except (FileNotFoundError, json.JSONDecodeError):
                messages2 = []
            continue

        elif usrmsg == "/help":
            print(f"{CYAN}/exit - exits \n/reset - resets the current chat. \n/changechat - switches chats.\n/delete - deletes the current chat.{RESET}")
            continue

        # deletes chats.
        elif usrmsg == "/delete":
            os.remove(storage_path)
            show_chats()
            continue

        elif usrmsg == "/menu":
            menu()
            continue
        # otherwise, send the message to ollama.    
        else:
            messages2.append({"role": "user", "content": usrmsg})

        # generates ai response.
        response = client.chat.completions.create(
            model=ollamamodel,
            messages=messages2,
            extra_body={"keep_alive": 0}
        )
        
        clankermsg = response.choices[0].message.content
        messages2.append({"role": "assistant", "content": clankermsg})
        print(f"{GREEN}{BOLD}clanker: {RESET}{GREEN}{clankermsg}{RESET}\n")

# exit detection 2.
except KeyboardInterrupt:
    clear_terminal()
    print(f"{YELLOW}{BOLD}\n\nexiting...\n")

# exit detection 3.
finally:
    try:
        with open(storage_path, "w", encoding="utf-8") as file:
                json.dump(messages2, file, indent=2)
    except (FileNotFoundError):
        exit()
