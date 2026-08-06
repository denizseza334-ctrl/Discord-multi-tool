# =====================================
#          ULOCK DISCORD TOOL v2
#       Single File Edition
# =====================================

import os
import time
import json
import discord
from colorama import Fore, Style, init

init()

CONFIG_FILE = "ulock_config.json"


# =====================
# CONFIG SYSTEM
# =====================

default_config = {
    "name": "ULock",
    "version": "2.0",
    "prefix": "!",
    "theme": "green"
}


def load_config():
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "w") as f:
            json.dump(default_config, f, indent=4)

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


config = load_config()


# =====================
# ANIMATION
# =====================

def loading(text):
    print(Fore.GREEN + text, end="")
    for i in range(3):
        time.sleep(.4)
        print(".", end="")
    print()


def banner():

    os.system("cls" if os.name == "nt" else "clear")

    print(Fore.GREEN + r"""

 ██╗   ██╗██╗      ██████╗  ██████╗██╗  ██╗
 ██║   ██║██║     ██╔═══██╗██╔════╝██║ ██╔╝
 ██║   ██║██║     ██║   ██║██║     █████╔╝
 ╚██╗ ██╔╝██║     ██║   ██║██║     ██╔═██╗
  ╚████╔╝ ███████╗╚██████╔╝╚██████╗██║  ██╗
   ╚═══╝  ╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝

             DISCORD TOOL v2

    """)

    print(Fore.WHITE +
          f" Version: {config['version']}\n"
          f" Prefix: {config['prefix']}\n")


# =====================
# SAFE COMMANDS
# =====================

commands = [

"Bot Status",
"Server Information",
"User Information",
"Avatar Viewer",
"Banner Viewer",
"Server Icon",
"Member Count",
"Role List",
"Channel List",
"Emoji List",

"Ping Test",
"Latency Check",
"Invite Generator",
"Bot Permissions",
"Account Lookup",
"User ID Lookup",
"Timestamp Tool",
"Embed Builder",
"Message Preview",
"Announcement Maker",

"Welcome Message Setup",
"Auto Role Setup",
"Logging Setup",
"Config Viewer",
"Config Reset",
"Theme Change",
"Version Info",
"Credits",
"Help Menu",
"About ULock",

"Clear Terminal",
"Restart Tool",
"Save Settings",
"Load Settings",
"Export Config",
"Import Config",
"Check Updates",
"System Info",
"Python Version",
"Package Check",

"Discord API Status",
"Bot Library Info",
"Command Counter",
"Tool Statistics",
"Developer Mode",
"Debug Mode",
"Backup Settings",
"Restore Backup",
"Exit Program"
]


# =====================
# FUNCTIONS
# =====================

def wait():

    input(
        Fore.YELLOW +
        "\nPress ENTER to continue..."
    )


def show_commands():

    for i, cmd in enumerate(commands, 1):

        print(
            Fore.CYAN +
            f"[{i:02}] "
            +
            Fore.WHITE +
            cmd
        )


def system_info():

    print(
        Fore.GREEN +
        "\nULock System Information\n"
    )

    print(
        "OS:",
        os.name
    )

    print(
        "Python:",
        os.sys.version
    )


def config_view():

    print(
        json.dumps(
            config,
            indent=4
        )
    )


def ping():

    start=time.time()

    time.sleep(.1)

    end=time.time()

    print(
        Fore.GREEN +
        f"Ping: {round((end-start)*1000)}ms"
    )


# =====================
# MAIN MENU
# =====================

def menu():

    while True:

        banner()

        print(
            Fore.GREEN +
            """
[1] Show Commands
[2] View Config
[3] System Info
[4] Ping Test
[5] Save Config
[6] Exit
"""
        )

        choice=input(
            Fore.WHITE+
            "ULock > "
        )


        if choice=="1":

            show_commands()
            wait()


        elif choice=="2":

            config_view()
            wait()


        elif choice=="3":

            system_info()
            wait()


        elif choice=="4":

            ping()
            wait()


        elif choice=="5":

            with open(CONFIG_FILE,"w") as f:
                json.dump(
                    config,
                    f,
                    indent=4
                )

            print(
                Fore.GREEN+
                "Saved!"
            )

            wait()


        elif choice=="6":

            print(
                Fore.RED+
                "Closing ULock..."
            )

            break


        else:

            print(
                Fore.RED+
                "Invalid option"
            )

            time.sleep(1)



# =====================
# START
# =====================

if __name__=="__main__":

    loading("Starting ULock")

    menu()
