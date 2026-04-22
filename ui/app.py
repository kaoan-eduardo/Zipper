import os
import time
import threading
import tkinter as tk
from tkinter import filedialog, ttk, messagebox

from services.zip_service import compactar_pasta_com_progresso, validar_zip
from services.drive_service import copiar_arquivo_com_progresso
from services.checksum_service import gerar_sha256
from utils.formatters import formatar_tamanho, formatar_tempo


class ZipadorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Zipper")
        self.root.geometry("760x690")
        self.root.resizable(False, False)

        self.caminho_pasta = ""
        self.caminho_drive = ""
        self.caminho_zip_gerado = ""
        self.ultima_pasta_salva = os.getcwd()

        self.inicio_zip = 0.0
        self.inicio_upload = 0.0

        self.compactando = False
        self.enviando = False
        self.cancelar_compactacao = False

        self.sha_zip_original = ""
        self.sha_zip_drive = ""

        self.montar_interface()

    def montar_interface(self):
        frame = tk.Frame(self.root, padx=15, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="Compactador de Pastas em ZIP",
            font=("Arial", 16, "bold")
        ).pack(pady=(0, 10))

        self.label_pasta = tk.Label(
            frame,
            text="Pasta: nenhuma",
            fg="gray",
            anchor="w",
            justify="left",
            wraplength=720
        )
        self.label_pasta.pack(anchor="w")

        self.label_drive = tk.Label(
            frame,
            text="Drive: nenhuma",
            fg="gray",
            anchor="w",
            justify="left",
            wraplength=720
        )
        self.label_drive.pack(anchor="w", pady=(0, 12))

        botoes = tk.Frame(frame)
        botoes.pack(pady=(0, 10))

        self.btn_pasta = tk.Button(
            botoes,
            text="Selecionar Pasta",
            width=18,
            command=self.selecionar_pasta
        )
        self.btn_pasta.grid(row=0, column=0, padx=5, pady=5)

        self.btn_drive = tk.Button(
            botoes,
            text="Selecionar Drive",
            width=18,
            command=self.selecionar_drive
        )
        self.btn_drive.grid(row=0, column=1, padx=5, pady=5)

        self.btn_zip = tk.Button(
            botoes,
            text="Compactar",
            width=18,
            command=self.iniciar_zip,
            state="disabled"
        )
        self.btn_zip.grid(row=0, column=2, padx=5, pady=5)

        self.btn_upload = tk.Button(
            botoes,
            text="Enviar para Drive",
            width=18,
            command=self.iniciar_upload,
            state="disabled"
        )
        self.btn_upload.grid(row=0, column=3, padx=5, pady=5)

        self.btn_cancelar = tk.Button(
            botoes,
            text="Cancelar",
            width=18,
            command=self.cancelar_zip,
            state="disabled"
        )
        self.btn_cancelar.grid(row=1, column=2, padx=5, pady=5)

        tk.Label(
            frame,
            text="Progresso da compactação",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(10, 4))

        self.prog_zip = ttk.Progressbar(frame, length=700, mode="determinate")
        self.prog_zip.pack(pady=5)

        self.label_pct_zip = tk.Label(frame, text="0,00%")
        self.label_pct_zip.pack()

        self.label_status_zip = tk.Label(frame, text="Compactação: aguardando", anchor="w")
        self.label_status_zip.pack(fill="x")

        self.label_bytes_zip = tk.Label(frame, text="Processado: 0 B / 0 B", anchor="w")
        self.label_bytes_zip.pack(fill="x")

        self.label_tempo_zip = tk.Label(frame, text="Tempo restante: --", anchor="w")
        self.label_tempo_zip.pack(fill="x")

        tk.Label(
            frame,
            text="Progresso do envio",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(14, 4))

        self.prog_upload = ttk.Progressbar(frame, length=700, mode="determinate")
        self.prog_upload.pack(pady=5)

        self.label_pct_upload = tk.Label(frame, text="0,00%")
        self.label_pct_upload.pack()

        self.label_status_upload = tk.Label(frame, text="Upload: aguardando", anchor="w")
        self.label_status_upload.pack(fill="x")

        self.label_bytes_upload = tk.Label(frame, text="Enviado: 0 B / 0 B", anchor="w")
        self.label_bytes_upload.pack(fill="x")

        self.label_tempo_upload = tk.Label(frame, text="Tempo restante upload: --", anchor="w")
        self.label_tempo_upload.pack(fill="x")

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=12)

        self.resultado = tk.Label(
            frame,
            text="Resultado final aparecerá aqui.",
            justify="left",
            anchor="w",
            wraplength=720,
            fg="gray"
        )
        self.resultado.pack(fill="x")

    def atualizar_estado_botoes(self):
        if self.compactando:
            self.btn_zip.config(state="disabled")
            self.btn_upload.config(state="disabled")
            self.btn_pasta.config(state="disabled")
            self.btn_drive.config(state="disabled")
            self.btn_cancelar.config(state="normal")
            return

        if self.enviando:
            self.btn_zip.config(state="disabled")
            self.btn_upload.config(state="disabled")
            self.btn_pasta.config(state="disabled")
            self.btn_drive.config(state="disabled")
            self.btn_cancelar.config(state="disabled")
            return

        self.btn_pasta.config(state="normal")
        self.btn_drive.config(state="normal")
        self.btn_cancelar.config(state="disabled")

        self.btn_zip.config(state="normal" if self.caminho_pasta else "disabled")
        self.btn_upload.config(
            state="normal" if (self.caminho_zip_gerado and self.caminho_drive) else "disabled"
        )

    def selecionar_pasta(self):
        if self.compactando or self.enviando:
            return

        pasta = filedialog.askdirectory()
        if pasta:
            self.caminho_pasta = pasta
            self.label_pasta.config(text=f"Pasta: {pasta}", fg="black")
            self.atualizar_estado_botoes()

    def selecionar_drive(self):
        if self.compactando or self.enviando:
            return

        pasta = filedialog.askdirectory()
        if pasta:
            self.caminho_drive = pasta
            self.label_drive.config(text=f"Drive: {pasta}", fg="black")
            self.atualizar_estado_botoes()

    def iniciar_zip(self):
        if self.compactando or self.enviando or not self.caminho_pasta:
            return

        nome = time.strftime("%Y_%m_%d")
        caminho = filedialog.asksaveasfilename(
            defaultextension=".zip",
            filetypes=[("Arquivo ZIP", "*.zip")],
            initialfile=f"{nome}.zip",
            initialdir=self.ultima_pasta_salva
        )

        if not caminho:
            return

        self.ultima_pasta_salva = os.path.dirname(caminho)
        self.inicio_zip = time.time()
        self.compactando = True
        self.cancelar_compactacao = False
        self.sha_zip_original = ""
        self.sha_zip_drive = ""
        self.atualizar_estado_botoes()

        self.prog_zip["value"] = 0
        self.label_pct_zip.config(text="0,00%")
        self.label_status_zip.config(text="Compactação: preparando...")
        self.label_bytes_zip.config(text="Processado: 0 B / 0 B")
        self.label_tempo_zip.config(text="Tempo restante: --")
        self.resultado.config(text="Compactação em andamento...", fg="black")

        threading.Thread(target=self.zipar, args=(caminho,), daemon=True).start()

    def cancelar_zip(self):
        if self.compactando:
            self.cancelar_compactacao = True
            self.label_status_zip.config(text="Compactação: cancelando...")

    def zipar(self, destino: str):
        try:
            def progresso_zip(processados: int, total: int, eta: float):
                percentual = (processados / total) * 100 if total > 0 else 100
                self.root.after(
                    0,
                    self.atualizar_progresso_zip,
                    percentual,
                    processados,
                    total,
                    eta
                )

            self.root.after(0, lambda: self.label_status_zip.config(text="Compactação: em andamento"))

            compactar_pasta_com_progresso(
                pasta_origem=self.caminho_pasta,
                caminho_zip=destino,
                callback_progresso=progresso_zip,
                cancelar_callback=lambda: self.cancelar_compactacao
            )

            validado = validar_zip(destino)
            tempo_total = time.time() - self.inicio_zip
            self.caminho_zip_gerado = destino
            self.sha_zip_original = gerar_sha256(destino)

            self.root.after(0, self.finalizar_zip, destino, validado, tempo_total)

        except Exception as e:
            if str(e) == "CANCELADO":
                try:
                    if os.path.exists(destino):
                        os.remove(destino)
                except Exception:
                    pass

                self.root.after(0, self.finalizar_cancelamento_zip)
            else:
                self.root.after(0, lambda: self.tratar_erro_zip(str(e)))

    def atualizar_progresso_zip(self, percentual: float, processados: int, total: int, eta: float):
        self.prog_zip["value"] = percentual
        self.label_pct_zip.config(text=f"{percentual:.2f}%".replace(".", ","))
        self.label_bytes_zip.config(
            text=f"Processado: {formatar_tamanho(processados)} / {formatar_tamanho(total)}"
        )
        self.label_tempo_zip.config(text=f"Tempo restante: {formatar_tempo(eta)}")

    def finalizar_zip(self, destino: str, validado: bool, tempo_total: float):
        self.compactando = False
        self.cancelar_compactacao = False
        self.label_status_zip.config(text="Compactação: concluída")
        self.label_tempo_zip.config(text="Tempo restante: 0s")

        if validado:
            texto = (
                "Compactado e validado com sucesso.\n\n"
                f"Tempo total: {formatar_tempo(tempo_total)}\n\n"
                f"SHA-256 do ZIP:\n{self.sha_zip_original}\n\n"
                f"Arquivo:\n{destino}"
            )
        else:
            texto = (
                "Compactação concluída, mas a validação falhou.\n\n"
                f"Tempo total: {formatar_tempo(tempo_total)}\n\n"
                f"Arquivo:\n{destino}"
            )

        self.resultado.config(text=texto, fg="black")
        self.atualizar_estado_botoes()
        messagebox.showinfo("Concluído", "Compressão concluída")

    def finalizar_cancelamento_zip(self):
        self.compactando = False
        self.cancelar_compactacao = False
        self.prog_zip["value"] = 0
        self.label_pct_zip.config(text="0,00%")
        self.label_status_zip.config(text="Compactação: cancelada")
        self.label_bytes_zip.config(text="Processado: 0 B / 0 B")
        self.label_tempo_zip.config(text="Tempo restante: --")
        self.resultado.config(text="Operação cancelada pelo usuário.", fg="red")
        self.atualizar_estado_botoes()
        messagebox.showinfo("Cancelado", "A compactação foi cancelada com segurança.")

    def tratar_erro_zip(self, mensagem: str):
        self.compactando = False
        self.cancelar_compactacao = False
        self.label_status_zip.config(text="Compactação: erro")
        self.atualizar_estado_botoes()
        messagebox.showerror("Erro", mensagem)

    def iniciar_upload(self):
        if self.compactando or self.enviando:
            return

        if not self.caminho_drive or not self.caminho_zip_gerado:
            return

        messagebox.showinfo(
            "Envio para o Drive",
            "Verifique no aplicativo do Google Drive o status do envio."
        )

        self.inicio_upload = time.time()
        self.enviando = True
        self.atualizar_estado_botoes()

        self.prog_upload["value"] = 0
        self.label_pct_upload.config(text="0,00%")
        self.label_status_upload.config(text="Upload: preparando...")
        self.label_bytes_upload.config(text="Enviado: 0 B / 0 B")
        self.label_tempo_upload.config(text="Tempo restante upload: --")

        threading.Thread(target=self.upload, daemon=True).start()

    def upload(self):
        try:
            def progresso_upload(enviado: int, total: int, eta: float):
                percentual = (enviado / total) * 100 if total > 0 else 100
                self.root.after(
                    0,
                    self.atualizar_progresso_upload,
                    percentual,
                    enviado,
                    total,
                    eta
                )

            self.root.after(0, lambda: self.label_status_upload.config(text="Upload: em andamento"))

            destino = copiar_arquivo_com_progresso(
                origem=self.caminho_zip_gerado,
                pasta_destino=self.caminho_drive,
                callback_progresso=progresso_upload
            )

            self.sha_zip_drive = gerar_sha256(destino)
            hash_ok = self.sha_zip_original == self.sha_zip_drive

            self.root.after(0, self.finalizar_upload, destino, hash_ok)

        except Exception as e:
            self.root.after(0, lambda: self.tratar_erro_upload(str(e)))

    def atualizar_progresso_upload(self, percentual: float, enviado: int, total: int, eta: float):
        self.prog_upload["value"] = percentual
        self.label_pct_upload.config(text=f"{percentual:.2f}%".replace(".", ","))
        self.label_bytes_upload.config(
            text=f"Enviado: {formatar_tamanho(enviado)} / {formatar_tamanho(total)}"
        )
        self.label_tempo_upload.config(text=f"Tempo restante upload: {formatar_tempo(eta)}")

    def finalizar_upload(self, destino: str, hash_ok: bool):
        self.enviando = False
        self.label_status_upload.config(text="Upload: concluído")
        self.label_tempo_upload.config(text="Tempo restante upload: 0s")
        self.atualizar_estado_botoes()

        texto_extra = (
            f"\n\nEnviado para:\n{destino}\n\n"
            f"SHA-256 no Drive:\n{self.sha_zip_drive}\n\n"
            f"Integridade após cópia: {'OK' if hash_ok else 'FALHOU'}"
        )

        self.resultado.config(
            text=self.resultado.cget("text") + texto_extra,
            fg="black"
        )

        if hash_ok:
            messagebox.showinfo("Upload concluído", "Arquivo enviado e checksum validado com sucesso.")
        else:
            messagebox.showwarning("Atenção", "Upload concluído, mas o checksum não confere.")

    def tratar_erro_upload(self, mensagem: str):
        self.enviando = False
        self.label_status_upload.config(text="Upload: erro")
        self.atualizar_estado_botoes()
        messagebox.showerror("Erro no upload", mensagem)