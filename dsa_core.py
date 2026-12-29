
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
import subprocess

APP_NAME = "DSA CORE 2.0"
MINECRAFT_DIR = os.path.join(
    os.getenv("APPDATA", ""),
    ".minecraft"
)
MODS_DIR = os.path.join(MINECRAFT_DIR, "mods")
RESOURCEPACK_DIR = os.path.join(
    MINECRAFT_DIR, "resourcepacks"
)

class DSACore:
    def __init__(self, root):
        self.root = root
        self.dark = True
        self.root.title(APP_NAME)
        self.root.geometry("950x620")
        self.root.minsize(750, 500)
        self.draw()

    def draw(self):
        bg = "#111318" if self.dark else "#f4f4f4"
        fg = "#ffffff" if self.dark else "#171717"
        panel = "#20232b" if self.dark else "#ffffff"

        self.root.configure(bg=bg)

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(
            self.root,
            text="DSA CORE",
            font=("Arial", 32, "bold"),
            bg=bg, fg=fg
        ).pack(pady=(25, 0))

        tk.Label(
            self.root,
            text="MINECRAFT CLIENT",
            font=("Arial", 10, "bold"),
            bg=bg, fg="#999999"
        ).pack(pady=5)

        content = tk.Frame(self.root, bg=panel)
        content.pack(fill="both", expand=True, padx=35, pady=25)

        tk.Label(
            content,
            text="WELCOME TO DSA CORE",
            font=("Arial", 22, "bold"),
            bg=panel, fg=fg
        ).pack(pady=(30, 10))

        tk.Label(
            content,
            text="Minecraft Java Edition | Fabric 1.21.11",
            font=("Arial", 12),
            bg=panel, fg="#999999"
        ).pack(pady=5)

        self.button(content, "PLAY MINECRAFT",
                    self.play, "#ffffff", "#111111")

        self.button(content, "IMPORT MOD (.JAR)",
                    self.add_mod, "#303641", "#ffffff")

        self.button(content, "IMPORT RESOURCE PACK",
                    self.add_resourcepack, "#303641", "#ffffff")

        self.button(content, "OPEN MODS FOLDER",
                    self.open_mods, "#303641", "#ffffff")

        self.button(content, "CHANGE THEME",
                    self.toggle_theme, "#303641", "#ffffff")

        tk.Label(
            content,
            text="DSA CORE 2.0 | MADE FOR DSA",
            bg=panel, fg="#888888"
        ).pack(side="bottom", pady=20)

    def button(self, parent, text, command, bg, fg):
        tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            bg=bg, fg=fg,
            relief="flat",
            padx=25, pady=13,
            cursor="hand2"
        ).pack(pady=8)

    def play(self):
        messagebox.showinfo(
            "DSA CORE",
            "Minecraft launcher integration is not ready yet. "
            "Install the official Minecraft Launcher first."
        )

    def add_mod(self):
        os.makedirs(MODS_DIR, exist_ok=True)
        files = filedialog.askopenfilenames(
            title="Select Minecraft mods",
            filetypes=[("Minecraft Mods", "*.jar")]
        )

        for file in files:
            if file.lower().endswith(".jar"):
                shutil.copy2(file, MODS_DIR)

        if files:
            messagebox.showinfo(
                "DSA CORE", "Mod import completed!"
            )

    def add_resourcepack(self):
        os.makedirs(RESOURCEPACK_DIR, exist_ok=True)
        files = filedialog.askopenfilenames(
            title="Select resource packs",
            filetypes=[("Resource Packs", "*.zip")]
        )

        for file in files:
            if file.lower().endswith(".zip"):
                shutil.copy2(file, RESOURCEPACK_DIR)

        if files:
            messagebox.showinfo(
                "DSA CORE", "Resource pack import completed!"
            )

    def open_mods(self):
        os.makedirs(MODS_DIR, exist_ok=True)
        os.startfile(MODS_DIR)

    def toggle_theme(self):
        self.dark = not self.dark
        self.draw()


if __name__ == "__main__":
    root = tk.Tk()
    DSACore(root)
    root.mainloop()
