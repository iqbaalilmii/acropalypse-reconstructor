# Acropalypse CLI Multi-Tool 

A lightweight, headless Python script designed to detect and reconstruct cropped images that are vulnerable to the **Acropalypse** vulnerability (**CVE-2023-21036** for Google Pixel Markup and **CVE-2023-28303** for Windows Snipping Tool).

This tool allows you to recover trailing pixel data from vulnerable PNG/GIF files directly via the Command Line Interface (CLI), making it perfect for environments without a display server (e.g., WSL, SSH sessions, or headless Linux servers).

---

##  Features
* **Universal Recovery:** Supports both Windows Snipping Tool (RGBA) and Google Pixel (RGB) profiles.
* **Auto-Detection:** Checks if a PNG file contains trailing bytes before attempting reconstruction.
* **Headless Friendly:** Completely bypassed from GUI dependencies like `Tkinter` or `sv_ttk`.

---

##  Prerequisites

Before running the script, make sure you have installed the required image processing library.

```bash
pip install pillow
