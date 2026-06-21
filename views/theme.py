"""Tema & komponen UI bersama (warna, font, tombol, style tabel)."""
import tkinter as tk
from tkinter import ttk

# ---- Palet warna ----
BG = "#eef2f7"        # latar utama
CARD = "#ffffff"      # latar kartu
PRIMARY = "#4f46e5"   # indigo (aksen utama)
PRIMARY_DARK = "#4338ca"
TEXT = "#1e293b"      # teks gelap
MUTED = "#64748b"     # teks abu
SUCCESS = "#16a34a"   # hijau
WARNING = "#f59e0b"   # oranye
DANGER = "#ef4444"    # merah
INFO = "#0ea5e9"      # biru muda

FONT = "Segoe UI"


def setup_styles(root):
    """Atur tema global + style Treeview. Panggil sekali saat app mulai."""
    root.configure(bg=BG)
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(
        "Treeview",
        rowheight=30,
        font=(FONT, 10),
        background=CARD,
        fieldbackground=CARD,
        borderwidth=0,
    )
    style.configure(
        "Treeview.Heading",
        font=(FONT, 10, "bold"),
        background=PRIMARY,
        foreground="white",
        relief="flat",
        padding=6,
    )
    style.map("Treeview.Heading", background=[("active", PRIMARY_DARK)])
    style.map("Treeview", background=[("selected", "#c7d2fe")],
              foreground=[("selected", TEXT)])
    return style


def make_button(parent, text, command, color=PRIMARY, width=16, fg="white"):
    """Tombol flat modern + efek hover."""
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        font=(FONT, 10, "bold"),
        bg=color,
        fg=fg,
        activebackground=color,
        activeforeground=fg,
        relief="flat",
        cursor="hand2",
        width=width,
        bd=0,
        pady=8,
    )

    def _on_enter(_):
        btn.configure(bg=_darken(color))

    def _on_leave(_):
        btn.configure(bg=color)

    btn.bind("<Enter>", _on_enter)
    btn.bind("<Leave>", _on_leave)
    return btn


def stat_card(parent, judul, nilai, warna=PRIMARY):
    """Kartu statistik kecil. Return (frame, label_nilai) supaya nilainya bisa di-update."""
    card = tk.Frame(parent, bg=CARD, padx=16, pady=12, highlightthickness=0)
    strip = tk.Frame(card, bg=warna, width=4)
    strip.pack(side="left", fill="y", padx=(0, 12))
    isi = tk.Frame(card, bg=CARD)
    isi.pack(side="left")
    tk.Label(isi, text=judul, font=(FONT, 9), bg=CARD, fg=MUTED).pack(anchor="w")
    lbl = tk.Label(isi, text=str(nilai), font=(FONT, 18, "bold"), bg=CARD, fg=warna)
    lbl.pack(anchor="w")
    return card, lbl


def _darken(hex_color, factor=0.85):
    """Gelapkan warna hex sedikit (buat efek hover)."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (int(c * factor) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"
