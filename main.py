# hacker_cat_menu.py
# Run with: python3 hacker_cat_menu.py

import os
import sys

# Clear screen function (works on Windows + Linux/macOS)
clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')

# Your epic ASCII art
ascii_art = r"""
           .'\   /`.
         .'.-.`-'.-.`.
    ..._:   .-. .-.   :_...
  .'    '-.(o ) (o ).-'    `.
 :  _    _ _`~(_)~`_ _    _  :
:  /:   ' .-=_   _=-. `   ;\  :
:   :|-.._  '     `  _..-|:   :
 :   `:| |`:-:-.-:-:'| |:'   :
  `.   `.| | | | | | |.'   .'
    `.   `-:_| | |_:-'   .'
       `-._   ````    _.-'
          ``-------''


 _____ ______   ________  ________  ___  ___  _________  ___     
|\   _ \  _   \|\   __  \|\   __  \|\  \|\  \|\___   ___\\  \    
\ \  \\\__\ \  \ \  \|\  \ \  \|\  \ \  \\\  \|___ \  \_\ \  \   
 \ \  \\|__| \  \ \   __  \ \   _  _\ \  \\\  \   \ \  \ \ \  \  
  \ \  \    \ \  \ \  \ \  \ \  \\  \\ \  \\\  \   \ \  \ \ \  \ 
   \ \__\    \ \__\ \__\ \__\ \__\\ _\\ \_______\   \ \__\ \ \__\
    \|__|     \|__|\|__|\|__|\|__|\|__|\|_______|    \|__|  \|__|
                                                                 
                                                                 
———————————————————————————————————————————————————————————————
"""

# Gradient color palettes (dark → light)
gradients = {
    "1": ("Red", [
        "\033[38;2;139;0;0m", "\033[38;2;178;0;0m", "\033[38;2;205;0;0m",
        "\033[38;2;220;20;20m", "\033[38;2;239;50;50m", "\033[38;2;255;69;69m",
        "\033[38;2;255;99;99m", "\033[38;2;255;130;130m", "\033[38;2;255;160;160m", "\033[38;2;255;190;190m"
    ]),
    "2": ("Green", [
        "\033[38;2;0;100;0m", "\033[38;2;0;140;0m", "\033[38;2;0;180;0m",
        "\033[38;2;50;205;50m", "\033[38;2;100;255;100m", "\033[38;2;144;238;144m",
        "\033[38;2;173;255;47m", "\033[38;2;50;255;50m", "\033[38;2;152;251;152m", "\033[38;2;200;255;200m"
    ]),
    "3": ("Blue", [
        "\033[38;2;0;0;139m", "\033[38;2;0;0;180m", "\033[38;2;0;0;220m",
        "\033[38;2;30;144;255m", "\033[38;2;100;149;237m", "\033[38;2;135;206;255m",
        "\033[38;2;173;216;230m", "\033[38;2;176;224;230m", "\033[38;2;200;230;255m", "\033[38;2;220;240;255m"
    ]),
    "4": ("Pink", [
        "\033[38;2;139;0;139m", "\033[38;2;199;21;133m", "\033[38;2;219;112;147m",
        "\033[38;2;255;20;147m", "\033[38;2;255;105;180m", "\033[38;2;255;130;171m",
        "\033[38;2;255;174;201m", "\033[38;2;255;181;197m", "\033[38;2;255;209;220m", "\033[38;2;255;220;230m"
    ]),
    "5": ("Purple", [
        "\033[38;2;75;0;130m", "\033[38;2;128;0;128m", "\033[38;2;147;112;219m",
        "\033[38;2;186;85;211m", "\033[38;2;200;162;200m", "\033[38;2;218;112;214m",
        "\033[38;2;221;160;221m", "\033[38;2;230;190;230m", "\033[38;2;240;200;240m", "\033[38;2;245;222;245m"
    ]),
    "6": ("Yellow", [
        "\033[38;2;139;100;0m", "\033[38;2;180;140;0m", "\033[38;2;212;175;55m",
        "\033[38;2;255;215;0m", "\033[38;2;255;223;100m", "\033[38;2;255;228;150m",
        "\033[38;2;255;235;180m", "\033[38;2;255;240;200m", "\033[38;2;255;245;220m", "\033[38;2;255;250;240m"
    ]),
}

RESET = "\033[0m"

def print_cat(color_list):
    lines = ascii_art.strip().split('\n')
    for i, line in enumerate(lines):
        color = color_list[i % len(color_list)]
        print(f"{color}{line}{RESET}")
    print()

def show_menu():
    print("\033[1;35m" + "═" * 60)
    print("       HACKER CAT – Gradient Edition")
    print("═" * 60 + "\033[0m")
    for key, (name, _) in gradients.items():
        print(f"   \033[1m{key}.\033[0m Change color → \033[1;3{key}m{name}\033[0m")
    print(f"   \033[1m{len(gradients)+1}.\033[0m \033[31mExit\033[0m")
    print("═" * 60)

def main():
    current_colors = gradients["1"][1]  # Start with red
    while True:
        clear()
        print_cat(current_colors)
        show_menu()
        
        choice = input("\nChoose an option → ").strip()
        
        if choice in gradients:
            current_colors = gradients[choice][1]
            name = gradients[choice][0]
            print(f"\n\033[1;33mColor changed to {name}!\033[0m")
            input("\nPress Enter to continue...")
        
        elif choice == str(len(gradients) + 1) or choice.lower() in ["exit", "quit", "q"]:
            clear()
            print("\033[91m\n       Goodbye, hacker cat is sleeping... zzz\033[0m\n")
            sys.exit(0)
        
        else:
            print("\033[91m\nInvalid option! Try again.\033[0m")
            input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n\033[91mCat ran away! (Ctrl+C)\033[0m")
