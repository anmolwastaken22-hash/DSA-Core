"""
DSA Core — Minecraft companion launcher
Python 3.10+ | Windows-first, also supports macOS/Linux.
This app manages a Fabric mods folder and plays local MP3 files.
It opens the official Minecraft Launcher; it does not authenticate or download Minecraft.
"""
from __future__ import annotations
import os, sys, shutil, subprocess, platform
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

APP_NAME = "DSA Core"
MC_VERSION = "1.21.11"
FABRIC_PROFILE = "fabric-loader (Minecraft 1.21.11)"
HOME = Path.home()
if sys.platform == "win32":
    MC_DIR = Path(os.environ.get("APPDATA", HOME)) / ".minecraft"
elif sys.platform == "darwin":
    MC_DIR = HOME / "Library" / "Application Support" / "minecraft"
else:
    MC_DIR = HOME / ".minecraft"
MODS_DIR = MC_DIR / "mods"
CONFIG_DIR = HOME / ".dsa-core"
CONFIG_DIR.mkdir(exist_ok=True)
MUSIC_DIR = CONFIG_DIR / "music"
MUSIC_DIR.mkdir(exist_ok=True)

try:
    import pygame
    PYGAME_AVAILABLE = True
except Exception:
    pygame = None
    PYGAME_AVAILABLE = False

class DSACore:
    def __init__(self, root):
        self.root = root
        self.dark = False
        self.tracks = []
        self.current_track = None
        self.playing = False
        self.root.title("DSA Core")
        self.root.geometry("1040x700")
        self.root.minsize(900, 620)
        self.set_theme()
        self.build_ui()
        self.refresh_mods()
        self.refresh_music()
        if PYGAME_AVAILABLE:
            try:
                pygame.mixer.init()
            except Exception:
                pass

    def colors(self):
        if self.dark:
            return {"bg":"#111318","panel":"#1b1f27","panel2":"#242a35","fg":"#f4f6fb","muted":"#a7afbd","accent":"#8ab4ff","line":"#343b49"}
        return {"bg":"#f4f6fa","panel":"#ffffff","panel2":"#edf1f7","fg":"#172033","muted":"#687386","accent":"#315fbd","line":"#dce2eb"}

    def set_theme(self):
        c = self.colors()
        self.root.configure(bg=c["bg"])
        style = ttk.Style()
        try: style.theme_use("clam")
        except Exception: pass
        style.configure(".", font=("Segoe UI", 10))
        style.configure("TFrame", background=c["bg"])
        style.configure("Panel.TFrame", background=c["panel"])
        style.configure("TLabel", background=c["bg"], foreground=c["fg"])
        style.configure("Muted.TLabel", background=c["bg"], foreground=c["muted"])
        style.configure("Panel.TLabel", background=c["panel"], foreground=c["fg"])
        style.configure("Title.TLabel", background=c["bg"], foreground=c["fg"], font=("Segoe UI", 24, "bold"))
        style.configure("Sub.TLabel", background=c["bg"], foreground=c["muted"], font=("Segoe UI", 10))
        style.configure("TButton", padding=(12,8), background=c["panel2"], foreground=c["fg"], bordercolor=c["line"])
        style.map("TButton", background=[("active", c["accent"])], foreground=[("active", "#ffffff")])
        style.configure("Accent.TButton", padding=(14,10), background=c["accent"], foreground="#ffffff")
        style.configure("TNotebook", background=c["bg"], borderwidth=0)
        style.configure("TNotebook.Tab", padding=(18,10), background=c["panel2"], foreground=c["fg"])
        style.map("TNotebook.Tab", background=[("selected", c["panel"])])
        style.configure("Treeview", background=c["panel"], fieldbackground=c["panel"], foreground=c["fg"], rowheight=30)
        style.configure("Treeview.Heading", background=c["panel2"], foreground=c["fg"])
        style.map("Treeview", background=[("selected", c["accent"])], foreground=[("selected", "#ffffff")])

    def rebuild_theme(self):
        for w in self.root.winfo_children(): w.destroy()
        self.set_theme()
        self.build_ui()
        self.refresh_mods()
        self.refresh_music()

    def build_ui(self):
        c = self.colors()
        outer = ttk.Frame(self.root, padding=24)
        outer.pack(fill="both", expand=True)
        header = ttk.Frame(outer)
        header.pack(fill="x", pady=(0,18))
        titlebox = ttk.Frame(header)
        titlebox.pack(side="left")
        ttk.Label(titlebox, text="DSA CORE", style="Title.TLabel").pack(anchor="w")
        ttk.Label(titlebox, text="PVP CLIENT COMPANION  •  MINECRAFT JAVA 1.21.11", style="Sub.TLabel").pack(anchor="w", pady=(2,0))
        ttk.Button(header, text=("☀  White mode" if self.dark else "☾  Dark mode"), command=self.toggle_theme).pack(side="right")
        status = ttk.Frame(outer, style="Panel.TFrame", padding=14)
        status.pack(fill="x", pady=(0,16))
        ttk.Label(status, text="FABRIC 1.21.11", style="Panel.TLabel", font=("Segoe UI",11,"bold")).pack(side="left")
        ttk.Label(status, text="  •  Mods  •  Local music  •  Performance-focused", style="Panel.TLabel").pack(side="left")
        self.tabs = ttk.Notebook(outer)
        self.tabs.pack(fill="both", expand=True)
        self.home_tab = ttk.Frame(self.tabs, padding=22)
        self.mods_tab = ttk.Frame(self.tabs, padding=22)
        self.music_tab = ttk.Frame(self.tabs, padding=22)
        self.tabs.add(self.home_tab, text="  HOME  ")
        self.tabs.add(self.mods_tab, text="  MOD MANAGER  ")
        self.tabs.add(self.music_tab, text="  MUSIC  ")
        self.build_home()
        self.build_mods()
        self.build_music()
        footer = ttk.Frame(outer)
        footer.pack(fill="x", pady=(14,0))
        ttk.Label(footer, text="DSA Core • Original community project", style="Sub.TLabel").pack(side="left")
        ttk.Label(footer, text="Use mods compatible with Fabric 1.21.11", style="Sub.TLabel").pack(side="right")

    def build_home(self):
        c = self.colors()
        ttk.Label(self.home_tab, text="Welcome to DSA Core", font=("Segoe UI",20,"bold")).pack(anchor="w")
        ttk.Label(self.home_tab, text="A clean, lightweight companion for your Minecraft PvP setup.", style="Muted.TLabel").pack(anchor="w", pady=(4,22))
        cards = ttk.Frame(self.home_tab)
        cards.pack(fill="x")
        for name, desc in [
            ("01  PERFORMANCE", "Use compatible optimization mods such as Sodium. Actual FPS depends on your PC and settings."),
            ("02  CUSTOM MODS", "Import, enable, disable, and remove your own Fabric .jar files."),
            ("03  MUSIC PLAYER", "Play MP3 files stored on your computer while you play."),
        ]:
            card = ttk.Frame(cards, style="Panel.TFrame", padding=16)
            card.pack(side="left", fill="both", expand=True, padx=(0,10))
            ttk.Label(card, text=name, style="Panel.TLabel", font=("Segoe UI",11,"bold")).pack(anchor="w")
            ttk.Label(card, text=desc, style="Panel.TLabel", wraplength=220, justify="left").pack(anchor="w", pady=(10,0))
        actions = ttk.Frame(self.home_tab)
        actions.pack(fill="x", pady=28)
        ttk.Button(actions, text="Open Minecraft Launcher", style="Accent.TButton", command=self.open_launcher).pack(side="left", padx=(0,10))
        ttk.Button(actions, text="Open .minecraft folder", command=self.open_mc_folder).pack(side="left")
        ttk.Button(actions, text="Open DSA music folder", command=self.open_music_folder).pack(side="left", padx=10)
        note = ("Before playing: install Fabric Loader for Minecraft 1.21.11, then select its profile in the official launcher. "
                "This companion does not download game files or sign in to Microsoft.")
        ttk.Label(self.home_tab, text=note, style="Muted.TLabel", wraplength=850, justify="left").pack(anchor="w", pady=(8,0))

    def build_mods(self):
        ttk.Label(self.mods_tab, text="Your installed mods", font=("Segoe UI",18,"bold")).pack(anchor="w")
        ttk.Label(self.mods_tab, text=f"Folder: {MODS_DIR}", style="Muted.TLabel").pack(anchor="w", pady=(4,14))
        cols = ("name","state","size")
        self.mod_tree = ttk.Treeview(self.mods_tab, columns=cols, show="headings", height=11)
        self.mod_tree.heading("name", text="MOD FILE")
        self.mod_tree.heading("state", text="STATUS")
        self.mod_tree.heading("size", text="SIZE")
        self.mod_tree.column("name", width=540)
        self.mod_tree.column("state", width=130, anchor="center")
        self.mod_tree.column("size", width=110, anchor="e")
        self.mod_tree.pack(fill="both", expand=True)
        row = ttk.Frame(self.mods_tab)
        row.pack(fill="x", pady=14)
        ttk.Button(row, text="＋ Import .jar mods", style="Accent.TButton", command=self.import_mods).pack(side="left")
        ttk.Button(row, text="Enable / Disable selected", command=self.toggle_mod).pack(side="left", padx=8)
        ttk.Button(row, text="Remove selected", command=self.remove_mod).pack(side="left")
        ttk.Button(row, text="Refresh", command=self.refresh_mods).pack(side="right")
        ttk.Label(self.mods_tab, text="Only use mods from sources you trust and check that each file supports Fabric + Minecraft 1.21.11. This tool cannot guarantee a mod is safe or compatible.", style="Muted.TLabel", wraplength=900).pack(anchor="w")

    def refresh_mods(self):
        if not hasattr(self, "mod_tree"): return
        for item in self.mod_tree.get_children(): self.mod_tree.delete(item)
        MODS_DIR.mkdir(parents=True, exist_ok=True)
        for p in sorted(MODS_DIR.iterdir()):
            if p.is_file() and (p.name.endswith(".jar") or p.name.endswith(".jar.disabled")):
                enabled = p.name.endswith(".jar")
                size = f"{p.stat().st_size/1024/1024:.1f} MB"
                self.mod_tree.insert("", "end", iid=str(p), values=(p.name, "Enabled" if enabled else "Disabled", size))

    def import_mods(self):
        files = filedialog.askopenfilenames(title="Select Fabric mod .jar files", filetypes=[("Java mod files","*.jar")])
        if not files: return
        MODS_DIR.mkdir(parents=True, exist_ok=True)
        copied, skipped = 0, []
        for src in files:
            source = Path(src)
            if source.suffix.lower() != ".jar":
                skipped.append(source.name); continue
            dest = MODS_DIR / source.name
            if dest.exists():
                if not messagebox.askyesno("Replace file?", f"{source.name} already exists. Replace it?"): 
                    skipped.append(source.name); continue
            try:
                shutil.copy2(source, dest); copied += 1
            except Exception as e:
                skipped.append(f"{source.name}: {e}")
        self.refresh_mods()
        messagebox.showinfo("Import complete", f"Imported: {copied}\nSkipped: {len(skipped)}")

    def selected_mod_path(self):
        selection = self.mod_tree.selection()
        return Path(selection[0]) if selection else None

    def toggle_mod(self):
        p = self.selected_mod_path()
        if not p: return messagebox.showinfo("Select a mod", "Choose a mod first.")
        target = p.with_name(p.name + ".disabled") if p.suffix == ".jar" else p.with_name(p.name[:-9])
        try: p.rename(target)
        except Exception as e: messagebox.showerror("Could not change mod", str(e))
        self.refresh_mods()

    def remove_mod(self):
        p = self.selected_mod_path()
        if not p: return messagebox.showinfo("Select a mod", "Choose a mod first.")
        if messagebox.askyesno("Remove mod", f"Remove {p.name} from the mods folder?"):
            try: p.unlink()
            except Exception as e: messagebox.showerror("Could not remove mod", str(e))
            self.refresh_mods()

    def build_music(self):
        ttk.Label(self.music_tab, text="DSA Music Player", font=("Segoe UI",18,"bold")).pack(anchor="w")
        ttk.Label(self.music_tab, text="Add local MP3 files or copy them into your DSA Core music folder.", style="Muted.TLabel").pack(anchor="w", pady=(4,14))
        self.track_list = tk.Listbox(self.music_tab, height=12, borderwidth=0, highlightthickness=1, font=("Segoe UI",11), selectmode="browse")
        self.track_list.pack(fill="both", expand=True, pady=(0,12))
        c = self.colors()
        self.track_list.configure(bg=c["panel"], fg=c["fg"], selectbackground=c["accent"], highlightbackground=c["line"])
        controls = ttk.Frame(self.music_tab)
        controls.pack(fill="x")
        ttk.Button(controls, text="＋ Add MP3", style="Accent.TButton", command=self.add_music).pack(side="left")
        ttk.Button(controls, text="Play", command=self.play_music).pack(side="left", padx=6)
        ttk.Button(controls, text="Pause", command=self.pause_music).pack(side="left")
        ttk.Button(controls, text="Stop", command=self.stop_music).pack(side="left", padx=6)
        ttk.Button(controls, text="Remove from playlist", command=self.remove_track).pack(side="left")
        vol = ttk.Frame(self.music_tab)
        vol.pack(fill="x", pady=(16,0))
        ttk.Label(vol, text="Volume").pack(side="left")
        self.volume = tk.DoubleVar(value=70)
        ttk.Scale(vol, from_=0, to=100, variable=self.volume, command=self.set_volume).pack(side="left", fill="x", expand=True, padx=12)
        self.music_status = ttk.Label(self.music_tab, text="Ready", style="Muted.TLabel")
        self.music_status.pack(anchor="w", pady=(10,0))
        if not PYGAME_AVAILABLE:
            self.music_status.configure(text="Install requirements (pygame) to enable MP3 playback.")

    def refresh_music(self):
        if not hasattr(self, "track_list"): return
        self.track_list.delete(0, "end")
        self.tracks = sorted(MUSIC_DIR.glob("*.mp3"))
        for p in self.tracks: self.track_list.insert("end", p.name)

    def add_music(self):
        files = filedialog.askopenfilenames(title="Add MP3 music", filetypes=[("MP3 audio","*.mp3")])
        if not files: return
        for src in files:
            p = Path(src)
            try:
                dest = MUSIC_DIR / p.name
                if p.resolve() != dest.resolve(): shutil.copy2(p, dest)
            except Exception as e:
                messagebox.showerror("Could not add music", f"{p.name}: {e}")
        self.refresh_music()

    def selected_track(self):
        selected = self.track_list.curselection()
        return self.tracks[selected[0]] if selected and selected[0] < len(self.tracks) else None

    def play_music(self):
        p = self.selected_track()
        if not p: return messagebox.showinfo("Choose a track", "Select an MP3 file first.")
        if not PYGAME_AVAILABLE:
            return messagebox.showwarning("Music player needs pygame", "Close DSA Core, run: pip install -r requirements.txt, then reopen.")
        try:
            if not pygame.mixer.get_init(): pygame.mixer.init()
            pygame.mixer.music.load(str(p))
            pygame.mixer.music.set_volume(self.volume.get()/100)
            pygame.mixer.music.play()
            self.current_track = p
            self.playing = True
            self.music_status.configure(text=f"Playing: {p.name}")
        except Exception as e:
            messagebox.showerror("Playback error", str(e))

    def pause_music(self):
        if PYGAME_AVAILABLE and pygame.mixer.get_init():
            pygame.mixer.music.pause()
            self.music_status.configure(text="Paused")

    def stop_music(self):
        if PYGAME_AVAILABLE and pygame.mixer.get_init():
            pygame.mixer.music.stop()
        self.playing = False
        self.music_status.configure(text="Stopped")

    def set_volume(self, _value=None):
        if PYGAME_AVAILABLE and pygame.mixer.get_init():
            pygame.mixer.music.set_volume(self.volume.get()/100)

    def remove_track(self):
        p = self.selected_track()
        if not p: return
        if messagebox.askyesno("Remove track", f"Remove {p.name} from the DSA playlist?"):
            if self.current_track == p: self.stop_music()
            try: p.unlink()
            except Exception as e: messagebox.showerror("Error", str(e))
            self.refresh_music()

    def toggle_theme(self):
        self.dark = not self.dark
        self.rebuild_theme()

    def open_mc_folder(self):
        MC_DIR.mkdir(parents=True, exist_ok=True)
        self.open_path(MC_DIR)

    def open_music_folder(self):
        self.open_path(MUSIC_DIR)

    def open_path(self, path):
        try:
            if sys.platform == "win32": os.startfile(str(path))
            elif sys.platform == "darwin": subprocess.Popen(["open", str(path)])
            else: subprocess.Popen(["xdg-open", str(path)])
        except Exception as e: messagebox.showerror("Could not open folder", str(e))

    def open_launcher(self):
        candidates = []
        if sys.platform == "win32":
            candidates = [Path(os.environ.get("ProgramFiles", "C:/Program Files"))/"Minecraft Launcher"/"MinecraftLauncher.exe",
                          Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)"))/"Minecraft Launcher"/"MinecraftLauncher.exe"]
        elif sys.platform == "darwin":
            candidates = [Path("/Applications/Minecraft.app")]
        else:
            for cmd in (["minecraft-launcher"], ["minecraft-launcher-qt"]):
                try:
                    subprocess.Popen(cmd); return
                except Exception: pass
        for p in candidates:
            if p.exists():
                try:
                    if sys.platform == "darwin": subprocess.Popen(["open", str(p)])
                    else: os.startfile(str(p))
                    return
                except Exception: pass
        messagebox.showinfo("Open Minecraft Launcher", "Install/open the official Minecraft Launcher, then choose the Fabric 1.21.11 profile and press Play.")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    DSACore(tk.Tk()).run()
