# DSA Core — Source Project (v0.1.0)

An original, Lunar-inspired Minecraft companion launcher for **Minecraft Java 1.21.11 + Fabric**.

## Included
- White / dark desktop UI
- Import, enable/disable, and remove local Fabric `.jar` mods
- Local MP3 playlist player (add, play, pause, stop, volume)
- Opens the official Minecraft Launcher and Minecraft folders
- Modpack manifest with a starter list of mods to verify for 1.21.11

## Requirements
- Windows 10/11 recommended (macOS/Linux paths are supported in the source)
- Python 3.10+
- Java 21 for Minecraft 1.21.11
- Fabric Loader installed separately for Minecraft 1.21.11
- `pygame` for MP3 playback

## Run from source (Windows)
1. Install Python 3.10+ and Java 21.
2. Install Fabric Loader for Minecraft 1.21.11 using the official Fabric installer.
3. Extract this ZIP.
4. Open a terminal in the extracted `DSA-Core` folder.
5. Run:
   ```powershell
   py -m pip install -r requirements.txt
   py dsa_core.py
   ```
6. In DSA Core, import compatible `.jar` mods and add your MP3 files.
7. Click **Open Minecraft Launcher**, select the Fabric 1.21.11 profile, and press Play.

## Mods and safety
- Only install mods from sources you trust.
- Check each mod's page for **Minecraft 1.21.11 + Fabric** compatibility.
- Back up worlds before changing mods.
- A `.jar` file can contain executable code. Do not import unknown files.
- DSA Core does not scan mods for malware and cannot guarantee compatibility.
- Some mods require Fabric API or other dependencies; install those too.

## Important limitations of this starter build
- This is a source-code desktop companion, **not a compiled Windows `.exe`**.
- It does not download Minecraft, sign into Microsoft, or replace the official launcher.
- The mod manager places files in the default `.minecraft/mods` folder. If you use a custom game directory, update `MC_DIR` in `dsa_core.py`.
- The music player plays MP3 files while the companion app is open. It is not an in-game Minecraft mod and does not inject audio into the game.
- The included texture-pack entry is a placeholder; no copyrighted Lunar Client assets are included.
- The app is an early starter project and has not been tested on your PC.

## Project layout
- `dsa_core.py` — desktop application source
- `requirements.txt` — MP3 playback dependency
- `modpack-manifest.json` — Minecraft/Fabric target and mod suggestions
- `mods/` — empty folder for your own mod files (import through the app)
- `music/` — sample folder; the app stores imported MP3s in `~/.dsa-core/music`
