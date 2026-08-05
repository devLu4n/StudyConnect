import os


class CmdLine:
    def __init__(self):
        self.cmd = None

    def clear(self):
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

    def section(self, text):
        print(f"\n {text.upper()} ")

    def option(self, num, text):
        print(f" [{num}] {text}")

    def error(self, text):
        print(f"\n[ERRO] {text}")

    def success(self, text):
        print(f"\n[SUCESSO] {text}")

    def wait(self):
        input("\nPressione Enter para continuar...")

    def write(self, prompt):
        return input(f"{prompt}: ").strip()
