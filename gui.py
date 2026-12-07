import tkinter as tk
from tkinter import messagebox, ttk

from src import (
    AssentoComum,
    AssentoDBox,
    AssentoVIP,
    Cliente,
    ErroReserva,
    SessaoCinema,
)


class CineLocalApp:
    """Interface gráfica (Tkinter) para o sistema Cine-Local."""

    CORES_TIPO = {
        "Comum": "#2e7d32",  # Verde
        "VIP": "#1565c0",    # Azul
        "D-Box": "#6a1b9a",  # Roxo
    }
    COR_OCUPADO = "#c62828"  # Vermelho

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Cine-Local — Reserva de Ingressos (POO)")
        self.root.geometry("820x560")
        self.root.resizable(False, False)

        # Inicializa a sessão usando as classes de domínio
        self.sessao = SessaoCinema(filme="Interestelar", horario="19:30", preco_base=30.0)
        self._configurar_assentos_iniciais()

        self.assento_selecionado = tk.StringVar(value="Nenhum")
        self.nome_cliente = tk.StringVar()
        self.meia_entrada = tk.BooleanVar(value=False)
        self.botoes_assentos: dict[str, tk.Button] = {}

        self._construir_interface()
        self._atualizar_tela()

    def _configurar_assentos_iniciais(self) -> None:
        assentos = [
            AssentoComum("A1", self.sessao.preco_base),
            AssentoComum("A2", self.sessao.preco_base),
            AssentoComum("A3", self.sessao.preco_base),
            AssentoComum("A4", self.sessao.preco_base),
            AssentoVIP("VIP-01", self.sessao.preco_base),
            AssentoVIP("VIP-02", self.sessao.preco_base),
            AssentoDBox("DBOX-01", self.sessao.preco_base),
            AssentoDBox("DBOX-02", self.sessao.preco_base),
        ]
        for assento in assentos:
            self.sessao.adicionar_assento(assento)

    def _construir_interface(self) -> None:
        # Cabeçalho
        header = tk.Frame(self.root, bg="#1b263b", pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🎬 CINE-LOCAL — SISTEMA DE RESERVA DE ASSENTOS",
            font=("Segoe UI", 14, "bold"),
            fg="white",
            bg="#1b263b",
        ).pack()

        tk.Label(
            header,
            text=f"Filme: {self.sessao.filme}  |  Horário: {self.sessao.horario}  |  Preço Base: R$ {self.sessao.preco_base:.2f}",
            font=("Segoe UI", 10),
            fg="#cbd5e1",
            bg="#1b263b",
        ).pack(pady=(2, 0))

        # Corpo principal dividido em 2 colunas
        corpo = tk.Frame(self.root, padx=16, pady=14)
        corpo.pack(fill="both", expand=True)

        # Coluna Esquerda: Mapa da Sala
        frame_sala = tk.LabelFrame(
            corpo, text=" Mapa da Sala (Clique em um assento) ", font=("Segoe UI", 10, "bold"), padx=12, pady=10
        )
        frame_sala.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Tela do cinema
        tk.Label(
            frame_sala,
            text="━━━━━━━━━━━━━  TELA DO CINEMA  ━━━━━━━━━━━━━",
            font=("Segoe UI", 9, "bold"),
            fg="#475569",
        ).pack(pady=(0, 14))

        grid_assentos = tk.Frame(frame_sala)
        grid_assentos.pack()

        codigos = ["A1", "A2", "A3", "A4", "VIP-01", "VIP-02", "DBOX-01", "DBOX-02"]
        for idx, codigo in enumerate(codigos):
            row = idx // 2
            col = idx % 2
            btn = tk.Button(
                grid_assentos,
                text=codigo,
                width=16,
                height=2,
                font=("Segoe UI", 10, "bold"),
                fg="white",
                cursor="hand2",
                command=lambda c=codigo: self._selecionar_assento(c),
            )
            btn.grid(row=row, column=col, padx=8, pady=6)
            self.botoes_assentos[codigo] = btn

        # Legenda
        legenda = tk.Frame(frame_sala, pady=12)
        legenda.pack(side="bottom", fill="x")
        for texto, cor in [
            ("Comum (1x)", self.CORES_TIPO["Comum"]),
            ("VIP (1.5x)", self.CORES_TIPO["VIP"]),
            ("D-Box (1.8x)", self.CORES_TIPO["D-Box"]),
            ("Ocupado", self.COR_OCUPADO),
        ]:
            item = tk.Frame(legenda)
            item.pack(side="left", padx=6)
            tk.Label(item, bg=cor, width=2).pack(side="left")
            tk.Label(item, text=f" {texto}", font=("Segoe UI", 8)).pack(side="left")

        # Coluna Direita: Formulário de Venda e Recibo
        frame_direita = tk.Frame(corpo, width=350)
        frame_direita.pack(side="right", fill="both")

        form = tk.LabelFrame(
            frame_direita, text=" Dados da Reserva ", font=("Segoe UI", 10, "bold"), padx=12, pady=10
        )
        form.pack(fill="x")

        tk.Label(form, text="Assento selecionado:", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w")
        tk.Label(
            form, textvariable=self.assento_selecionado, font=("Segoe UI", 10, "bold"), fg="#0f172a"
        ).grid(row=0, column=1, sticky="w", padx=6)

        tk.Label(form, text="Nome do cliente:", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(form, textvariable=self.nome_cliente, width=26).grid(row=1, column=1, pady=(8, 0), padx=6)

        ttk.Checkbutton(
            form, text="Cliente possui meia-entrada (50% de desconto)", variable=self.meia_entrada
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 10))

        botoes_acao = tk.Frame(form)
        botoes_acao.grid(row=3, column=0, columnspan=2, pady=(2, 4))

        tk.Button(
            botoes_acao,
            text="Confirmar Venda",
            bg="#16a34a",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            width=16,
            cursor="hand2",
            command=self._confirmar_venda,
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            botoes_acao,
            text="Cancelar Reserva",
            bg="#dc2626",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            width=16,
            cursor="hand2",
            command=self._cancelar_reserva,
        ).pack(side="left")

        # Caixa de Recibo e Resumo Financeiro
        frame_log = tk.LabelFrame(
            frame_direita, text=" Recibo Emitido e Resumo ", font=("Segoe UI", 10, "bold"), padx=10, pady=8
        )
        frame_log.pack(fill="both", expand=True, pady=(10, 0))

        self.texto_saida = tk.Text(frame_log, height=13, width=40, font=("Consolas", 9), state="disabled", bg="#f8fafc")
        self.texto_saida.pack(fill="both", expand=True)

        self.label_resumo = tk.Label(
            frame_log, text="", font=("Segoe UI", 9, "bold"), fg="#1e293b", justify="left", pady=6
        )
        self.label_resumo.pack(anchor="w")

    def _selecionar_assento(self, codigo: str) -> None:
        self.assento_selecionado.set(codigo)

    def _confirmar_venda(self) -> None:
        codigo = self.assento_selecionado.get()
        if codigo == "Nenhum":
            messagebox.showwarning("Aviso", "Selecione um assento no mapa da sala primeiro.")
            return

        nome = self.nome_cliente.get().strip()
        if not nome:
            messagebox.showwarning("Aviso", "Informe o nome do cliente.")
            return

        try:
            cliente = Cliente(nome=nome, possui_meia_entrada=self.meia_entrada.get())
            ingresso = self.sessao.vender_ingresso(cliente, codigo)
            self._exibir_mensagem_recibo(ingresso.formatar_recibo())
            self.nome_cliente.set("")
            self.meia_entrada.set(False)
            self._atualizar_tela()
        except ErroReserva as exc:
            messagebox.showerror("Assento Indisponível", str(exc))
        except Exception as exc:
            messagebox.showerror("Erro", str(exc))

    def _cancelar_reserva(self) -> None:
        codigo = self.assento_selecionado.get()
        if codigo == "Nenhum":
            messagebox.showwarning("Aviso", "Selecione o assento ocupado que deseja liberar.")
            return

        try:
            self.sessao.cancelar_ingresso(codigo)
            self._exibir_mensagem_recibo(f"Reserva do assento {codigo} cancelada com sucesso.\nAssento liberado.")
            self._atualizar_tela()
        except KeyError as exc:
            messagebox.showinfo("Informação", str(exc))

    def _exibir_mensagem_recibo(self, texto: str) -> None:
        self.texto_saida.configure(state="normal")
        self.texto_saida.delete("1.0", tk.END)
        self.texto_saida.insert(tk.END, texto)
        self.texto_saida.configure(state="disabled")

    def _atualizar_tela(self) -> None:
        # Atualiza estado visual dos botões conforme o estado real dos objetos Assento
        for codigo, btn in self.botoes_assentos.items():
            assento = self.sessao._assentos[codigo]
            if assento.ocupado:
                btn.configure(bg=self.COR_OCUPADO, text=f"{codigo}\n[OCUPADO]")
            else:
                cor = self.CORES_TIPO.get(assento.tipo_descricao(), "#334155")
                btn.configure(bg=cor, text=f"{codigo}\nR$ {assento.calcular_preco():.2f}")

        self.label_resumo.configure(text=self.sessao.resumo_sessao())


def iniciar_interface() -> None:
    root = tk.Tk()
    CineLocalApp(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_interface()
