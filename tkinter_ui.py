import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
import os

# ── Theme constants ───────────────────────────────────────────────────────────
BG       = "#0d0d0d"
PANEL    = "#1a1a1a"
ACCENT   = "#e8ff4e"
BLUE     = "#4eaaff"
FG       = "#cccccc"
SUCCESS  = "#4eff8e"
ERROR    = "#ff4e4e"
BORDER   = "#2a2a2a"
FONT_M   = ("Courier New", 11)
FONT_B   = ("Courier New", 11, "bold")
FONT_H   = ("Courier New", 14, "bold")
FONT_T   = ("Courier New", 9)


# ── Helpers ───────────────────────────────────────────────────────────────────
def list_items():
    p = Path(".")
    items = list(p.rglob("*"))
    files   = [str(i) for i in items if i.is_file()]
    folders = [str(i) for i in items if i.is_dir()]
    return files, folders


def styled_btn(parent, text, command, width=22, accent=True):
    bg = ACCENT if accent else "#333333"
    fg = BG     if accent else FG
    btn = tk.Button(
        parent, text=text, command=command,
        bg=bg, fg=fg, activebackground="#ffffff",
        activeforeground=BG, relief="flat",
        font=FONT_B, cursor="hand2",
        width=width, pady=6
    )
    btn.bind("<Enter>", lambda e: btn.configure(bg="#ffffff" if accent else "#444"))
    btn.bind("<Leave>", lambda e: btn.configure(bg=bg))
    return btn


def styled_entry(parent, width=40, **kw):
    e = tk.Entry(
        parent, bg=PANEL, fg=ACCENT,
        insertbackground=ACCENT,
        relief="flat", font=FONT_M,
        width=width, highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=ACCENT, **kw
    )
    return e


def styled_label(parent, text, size=11, color=FG, bold=False):
    font = ("Courier New", size, "bold") if bold else ("Courier New", size)
    return tk.Label(parent, text=text, bg=BG, fg=color, font=font)


def section_label(parent, text):
    f = tk.Frame(parent, bg=BG)
    tk.Label(f, text=text, bg=BG, fg=ACCENT,
             font=("Courier New", 10, "bold")).pack(side="left")
    tk.Frame(f, bg=BORDER, height=1).pack(side="left", fill="x", expand=True, padx=(8, 0))
    return f


# ── Main App ──────────────────────────────────────────────────────────────────
class FileManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("File Manager")
        self.configure(bg=BG)
        self.geometry("980x660")
        self.resizable(True, True)
        self._build_ui()
        self.refresh_explorer()

    # ── Layout ────────────────────────────────────────────────────────────────
    def _build_ui(self):
        # Title bar
        title_bar = tk.Frame(self, bg=ACCENT, height=3)
        title_bar.pack(fill="x")

        header = tk.Frame(self, bg=BG, pady=10)
        header.pack(fill="x", padx=20)
        tk.Label(header, text="FILE MANAGER", bg=BG, fg=ACCENT,
                 font=("Courier New", 22, "bold")).pack(side="left")

        # Main split
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=0, pady=0)

        # ── Sidebar ──────────────────────────────────────────────────────────
        sidebar = tk.Frame(body, bg="#111111", width=230)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="EXPLORER", bg="#111111", fg=ACCENT,
                 font=("Courier New", 12, "bold"), pady=10).pack()

        styled_btn(sidebar, "⟳  Refresh", self.refresh_explorer,
                   width=20, accent=True).pack(pady=(0, 12))

        # Folder list
        tk.Label(sidebar, text="📁 FOLDERS", bg="#111111",
                 fg=BLUE, font=FONT_B, anchor="w").pack(fill="x", padx=14)
        self.folder_listbox = tk.Listbox(
            sidebar, bg="#111111", fg=BLUE, selectbackground=BORDER,
            relief="flat", font=FONT_T, height=8,
            highlightthickness=0, borderwidth=0
        )
        self.folder_listbox.pack(fill="x", padx=10, pady=(2, 10))

        # File list
        tk.Label(sidebar, text="📄 FILES", bg="#111111",
                 fg=FG, font=FONT_B, anchor="w").pack(fill="x", padx=14)
        self.file_listbox = tk.Listbox(
            sidebar, bg="#111111", fg=FG, selectbackground=BORDER,
            relief="flat", font=FONT_T, height=12,
            highlightthickness=0, borderwidth=0
        )
        self.file_listbox.pack(fill="both", expand=True, padx=10, pady=(2, 10))

        # ── Notebook (right panel) ────────────────────────────────────────────
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook",         background=BG,    borderwidth=0)
        style.configure("TNotebook.Tab",     background=PANEL, foreground=FG,
                        font=FONT_B, padding=[14, 6])
        style.map("TNotebook.Tab",
                  background=[("selected", ACCENT)],
                  foreground=[("selected", BG)])

        nb = ttk.Notebook(body)
        nb.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        tabs_cfg = [
            ("➕ Create File",    self._tab_create_file),
            ("📖 Read File",      self._tab_read_file),
            ("✏️ Update File",    self._tab_update_file),
            ("🗑 Delete File",    self._tab_delete_file),
            ("🔄 Rename File",    self._tab_rename_file),
            ("📁 New Folder",     self._tab_create_folder),
            ("🗑 Del Folder",     self._tab_delete_folder),
        ]
        for label, builder in tabs_cfg:
            frame = tk.Frame(nb, bg=BG, padx=24, pady=20)
            builder(frame)
            nb.add(frame, text=label)

        # Status bar
        self.status_var = tk.StringVar(value="Ready.")
        status_bar = tk.Label(
            self, textvariable=self.status_var,
            bg=PANEL, fg=FG, font=FONT_T,
            anchor="w", padx=12, pady=5
        )
        status_bar.pack(fill="x", side="bottom")

    # ── Explorer ──────────────────────────────────────────────────────────────
    def refresh_explorer(self):
        files, folders = list_items()
        self.file_listbox.delete(0, "end")
        self.folder_listbox.delete(0, "end")
        for f in files:
            self.file_listbox.insert("end", f"  {f}")
        for d in folders:
            self.folder_listbox.insert("end", f"  {d}")

    # ── Status helpers ────────────────────────────────────────────────────────
    def set_status(self, msg, ok=True):
        color = SUCCESS if ok else ERROR
        self.status_var.set(("✓  " if ok else "✗  ") + msg)

    # ── Tab builders ──────────────────────────────────────────────────────────
    def _tab_create_file(self, f):
        styled_label(f, "CREATE A NEW FILE", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "File name:").grid(row=1, column=0, sticky="w")
        self.cf_name = styled_entry(f)
        self.cf_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_label(f, "Content:").grid(row=2, column=0, sticky="nw", pady=(8, 0))
        self.cf_content = scrolledtext.ScrolledText(
            f, bg=PANEL, fg=ACCENT, insertbackground=ACCENT,
            relief="flat", font=FONT_M, width=44, height=10,
            highlightthickness=1, highlightbackground=BORDER
        )
        self.cf_content.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Create File", self._create_file).grid(
            row=3, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _create_file(self):
        name = self.cf_name.get().strip()
        content = self.cf_content.get("1.0", "end-1c")
        if not name:
            messagebox.showwarning("Input Error", "Please enter a file name.")
            return
        p = Path(name)
        if p.exists():
            messagebox.showerror("Error", f"'{name}' already exists.")
            return
        try:
            p.write_text(content)
            self.set_status(f"File '{name}' created.")
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_read_file(self, f):
        styled_label(f, "READ A FILE", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "File name:").grid(row=1, column=0, sticky="w")
        self.rf_name = styled_entry(f)
        self.rf_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Read File", self._read_file).grid(
            row=2, column=1, sticky="e", pady=8)

        self.rf_output = scrolledtext.ScrolledText(
            f, bg=PANEL, fg=SUCCESS, insertbackground=ACCENT,
            relief="flat", font=FONT_M, width=44, height=12,
            highlightthickness=1, highlightbackground=BORDER,
            state="disabled"
        )
        self.rf_output.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=4)
        f.columnconfigure(1, weight=1)
        f.rowconfigure(3, weight=1)

    def _read_file(self):
        name = self.rf_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a file name.")
            return
        p = Path(name)
        if not p.exists():
            messagebox.showerror("Error", f"'{name}' not found.")
            return
        try:
            text = p.read_text()
            self.rf_output.config(state="normal")
            self.rf_output.delete("1.0", "end")
            self.rf_output.insert("end", text if text else "(empty file)")
            self.rf_output.config(state="disabled")
            self.set_status(f"Showing '{name}'.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_update_file(self, f):
        styled_label(f, "UPDATE A FILE", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "File name:").grid(row=1, column=0, sticky="w")
        self.uf_name = styled_entry(f)
        self.uf_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_label(f, "Mode:").grid(row=2, column=0, sticky="w")
        self.uf_mode = tk.StringVar(value="Overwrite")
        mode_frame = tk.Frame(f, bg=BG)
        for val in ("Overwrite", "Append"):
            tk.Radiobutton(
                mode_frame, text=val, variable=self.uf_mode, value=val,
                bg=BG, fg=FG, selectcolor=PANEL,
                activebackground=BG, activeforeground=ACCENT,
                font=FONT_M
            ).pack(side="left", padx=(0, 12))
        mode_frame.grid(row=2, column=1, sticky="w", padx=(10, 0), pady=4)

        styled_label(f, "Content:").grid(row=3, column=0, sticky="nw", pady=(8, 0))
        self.uf_content = scrolledtext.ScrolledText(
            f, bg=PANEL, fg=ACCENT, insertbackground=ACCENT,
            relief="flat", font=FONT_M, width=44, height=9,
            highlightthickness=1, highlightbackground=BORDER
        )
        self.uf_content.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Update File", self._update_file).grid(
            row=4, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _update_file(self):
        name    = self.uf_name.get().strip()
        content = self.uf_content.get("1.0", "end-1c")
        mode    = "w" if self.uf_mode.get() == "Overwrite" else "a"
        if not name:
            messagebox.showwarning("Input Error", "Please enter a file name.")
            return
        p = Path(name)
        if not p.exists():
            messagebox.showerror("Error", f"'{name}' not found.")
            return
        try:
            with open(name, mode) as fh:
                fh.write(content)
            self.set_status(f"File '{name}' updated ({self.uf_mode.get().lower()}).")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_delete_file(self, f):
        styled_label(f, "DELETE A FILE", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "File name:").grid(row=1, column=0, sticky="w")
        self.df_name = styled_entry(f)
        self.df_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Delete File", self._delete_file, accent=False).grid(
            row=2, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _delete_file(self):
        name = self.df_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a file name.")
            return
        p = Path(name)
        if not p.exists():
            messagebox.showerror("Error", f"'{name}' not found.")
            return
        if messagebox.askyesno("Confirm Delete", f"Permanently delete '{name}'?"):
            try:
                os.remove(p)
                self.set_status(f"File '{name}' deleted.", ok=True)
                self.refresh_explorer()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_rename_file(self, f):
        styled_label(f, "RENAME A FILE", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "Current name:").grid(row=1, column=0, sticky="w")
        self.rn_old = styled_entry(f)
        self.rn_old.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_label(f, "New name:").grid(row=2, column=0, sticky="w")
        self.rn_new = styled_entry(f)
        self.rn_new.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Rename File", self._rename_file).grid(
            row=3, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _rename_file(self):
        old = self.rn_old.get().strip()
        new = self.rn_new.get().strip()
        if not old or not new:
            messagebox.showwarning("Input Error", "Please fill both fields.")
            return
        p = Path(old)
        if not p.exists():
            messagebox.showerror("Error", f"'{old}' not found.")
            return
        try:
            p.rename(new)
            self.set_status(f"Renamed '{old}' → '{new}'")
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_create_folder(self, f):
        styled_label(f, "CREATE A FOLDER", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "Folder name:").grid(row=1, column=0, sticky="w")
        self.mkdir_name = styled_entry(f)
        self.mkdir_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Create Folder", self._create_folder).grid(
            row=2, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _create_folder(self):
        name = self.mkdir_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a folder name.")
            return
        p = Path(name)
        if p.exists():
            messagebox.showerror("Error", f"'{name}' already exists.")
            return
        try:
            p.mkdir(parents=True)
            self.set_status(f"Folder '{name}' created.")
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ─────────────────────────────────────────────────────────────────────────
    def _tab_delete_folder(self, f):
        styled_label(f, "DELETE A FOLDER", 14, ACCENT, bold=True).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        styled_label(f, "Folder name:").grid(row=1, column=0, sticky="w")
        self.rmdir_name = styled_entry(f)
        self.rmdir_name.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        styled_btn(f, "Delete Folder", self._delete_folder, accent=False).grid(
            row=2, column=1, sticky="e", pady=(14, 0))
        f.columnconfigure(1, weight=1)

    def _delete_folder(self):
        name = self.rmdir_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a folder name.")
            return
        p = Path(name)
        if not p.exists():
            messagebox.showerror("Error", f"'{name}' not found.")
            return
        if messagebox.askyesno("Confirm Delete", f"Delete folder '{name}'?"):
            try:
                p.rmdir()
                self.set_status(f"Folder '{name}' deleted.")
                self.refresh_explorer()
            except OSError:
                messagebox.showerror("Error", f"'{name}' is not empty.")
            except Exception as e:
                messagebox.showerror("Error", str(e))


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = FileManagerApp()
    app.mainloop()