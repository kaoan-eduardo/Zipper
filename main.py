import tkinter as tk

from ui.app import ZipadorApp
from utils.paths import caminho_recurso


if __name__ == "__main__":
    root = tk.Tk()

    try:
        root.iconbitmap(caminho_recurso("icone.ico"))
    except Exception:
        pass

    app = ZipadorApp(root)
    app.atualizar_estado_botoes()
    root.mainloop()