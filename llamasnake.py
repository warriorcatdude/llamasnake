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

def print_olds(messages):
    if not messages:
        return
    for msg in messages:
        if msg["role"] == "user":
            print(f"{BOLD}ask the clanker:{RESET} {msg['content']}\n")
        elif msg["role"] == "assistant":
            print(f"{GREEN}{BOLD}clanker: {RESET}{GREEN}{msg['content']}{RESET}\n")

# makes the data folder.
storage_folder = "data"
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
    clear_terminal()
    print("1) reset clanker memory")
    print("2) delete chat")
    print("3) change chats")
    print("4) leave llamasnake")
    choice_menu = input(">> ")

    if not choice_menu:
        print_olds(messages2)

    

    
    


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
    clear_terminal()clear_terminal()
    print(f"{YELLOW}{BOLD}\n\nexiting...\n")

# exit detection 3.
finally:
    try:
        with open(storage_path, "w", encoding="utf-8") as file:
                json.dump(messages2, file, indent=2)
    except (FileNotFoundError):
        exit()
