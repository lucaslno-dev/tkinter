import customtkinter as ctk
import getpass
import time
from datetime import datetime
import threading
import queue
from baixar_relatorio import gerar_relatorio


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")

USER_NAME = "nascimento_lucas"

class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Relatórios")
        self.geometry("900x700")
        self.resizable(False, False)

        self.fila_logs = queue.Queue()

        #CRIAR DIVISÃO DA TELA
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0,weight=1)


        #PARTE LATERAL
        self.barra_lateral = ctk.CTkFrame(self, width= 200)
        self.barra_lateral.grid(row=0, column= 0, sticky="nswe")

        #PARTE RELATORIO
        self.janela_relatorio = ctk.CTkFrame(self, width=700)
        self.janela_relatorio.grid(row=0, column=1, sticky="nswe", padx=10)


        # CONFIGURAÇÃO JANELA RELATORIO
        self.janela_relatorio.grid_columnconfigure(0, weight=1)
        self.janela_relatorio.grid_rowconfigure(1, weight=1)



        # PARTE DE CIMA
        self.janela_relatorio_cima = ctk.CTkFrame(self.janela_relatorio)
        self.janela_relatorio_cima.grid(row=0, column=0, sticky="nswe", pady=(10,5))

        # PARTE DE BAIXO
        self.janela_relatorio_baixo = ctk.CTkFrame(self.janela_relatorio)
        self.janela_relatorio_baixo.grid(row=1, column=0, sticky="nswe", pady=(5,10))

        self.construir_abalateral()
        self.construir_abarelatorio()
        self.verificar_logs()

        

    def construir_abalateral(self):
        #para dar funcionalidade tem que passar uma função no parametro command = 
        self.titulo = ctk.CTkLabel(self.barra_lateral, text= "Relatórios", font=ctk.CTkFont(size= 24, weight='bold'))
        self.titulo.pack(pady= (30,5), padx=(20,20))

        self.subtitulo = ctk.CTkLabel(self.barra_lateral, text= f"{USER_NAME}", font=ctk.CTkFont(size= 12, weight='bold'))
        self.subtitulo.pack(pady= (0,5), padx=(20,20))

        self.botao_principal1 = ctk.CTkButton(self.barra_lateral, text= "Abertura de Conta")
        self.botao_principal1.pack(pady=(170, 30), padx=(10, 10))

        self.botao_principal2 = ctk.CTkButton(self.barra_lateral, text= "PAC")
        self.botao_principal2.pack(pady=(30, 30), padx=(10, 10))

        self.switch_mododark = ctk.CTkSwitch(self.barra_lateral, text="Modo Escuro", command=self.mudar_modo_dark)
        self.switch_mododark.select()
        self.switch_mododark.pack(side="bottom") #command= ctk.set_appearance_mode("light")

        self.botao_usuario = ctk.CTkButton(self.barra_lateral, text= "Usuário")
        self.botao_usuario.pack(pady=(30, 30), padx=(10, 10), side= "bottom")


    def construir_abarelatorio(self):

        # PARTE DE CIMA
        self.campo_nome = ctk.CTkLabel(self.janela_relatorio_cima, text= "Relatório Abertura de Conta",width= 300,font= ctk.CTkFont(family="Arial", size=28, weight="bold"))
        self.campo_nome.pack(pady=(20,20) )

        self.formato_arquivo = ctk.IntVar(value=1)
        #self.formato_arquivo.set(1)
        self.radio_label = ctk.CTkLabel(self.janela_relatorio_cima, text= "Tipo de arquivo:", font=ctk.CTkFont(size=15)).pack(pady=(20,5))
        self.radio_basico = ctk.CTkRadioButton(self.janela_relatorio_cima, text= "Excel", variable=self.formato_arquivo, value=1)
        self.radio_admin = ctk.CTkRadioButton(self.janela_relatorio_cima, text= "CSV", variable=self.formato_arquivo, value=2)

        self.radio_basico.pack(pady=(0,10))
        self.radio_admin.pack()

        self.checbox_notificacoes = ctk.CTkCheckBox(self.janela_relatorio_cima, text= "Abrir local do arquivo após a emissão?")
        self.checbox_notificacoes.pack(pady=(20,20))
        self.checbox_notificacoes.set(True)

        self.botao_baixar_relatorio = ctk.CTkButton(self.janela_relatorio_cima, text="Baixar Relatorio", fg_color="red", hover_color="darkred", command=self.iniciar_relatorio)
        self.botao_baixar_relatorio.pack(pady=(20, 20))

        # PARTE DE BAIXO
        self.botao_progresso = ctk.CTkButton(self.janela_relatorio_baixo, text="Aguardando...", state="disabled")
        self.botao_progresso.pack(pady= (5,5), side="bottom") 

        self.barra_progresso = ctk.CTkProgressBar(self.janela_relatorio_baixo,width=400)
        self.barra_progresso.pack(pady=(10,10), side="bottom")
        self.barra_progresso.set(0)

        # CAIXA DE LOGS
        self.label_logs = ctk.CTkLabel(
        self.janela_relatorio_baixo,
        text="Logs de execução",
        font=ctk.CTkFont(family="Arial",
            size=14,
            weight="bold"
            )
        ).pack()


        self.caixa_logs = ctk.CTkTextbox(self.janela_relatorio_baixo, width= 500, height=150)
        self.caixa_logs.pack(fill="both", expand= True, padx = 10, pady =10)
        self.caixa_logs.configure(state = "disable")

       



    def mudar_modo_dark(self):
        if self.switch_mododark.get() == 1:
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")

    def alternar_relatorio1(self):
        self.janela_abas = ctk.CTkTabview(self, width= 400)
        self.janela_abas.grid(row=0, column=1, sticky="nswe", padx=10)

        self.janela_abas.add("Perfil")
        self.janela_abas.add("Preferencia")
        self.janela_abas.add("Dashboard")

        self.construir_abaperfil()
        self.construir_abapreferencias()
        self.construir_abasistema()

    def alterar_relatorio2(self):
        self.janela_abas = ctk.CTkTabview(self, width= 400)
        self.janela_abas.grid(row=0, column=1, sticky="nswe", padx=10)

        self.janela_abas.add("Teste 1")
        self.janela_abas.add("Teste 2")
        self.janela_abas.add("Teste 3")

    def alterar_usuario(self):
        self.aba_usuario = ctk.CTkFrame(self, width= 400)
        self.aba_usuario.grid(row=0, column= 1, sticky="nswe")

        #self.janela_abas = 
        self.campo_nome = ctk.CTkLabel(self.aba_usuario, text= f"Usuário: {getpass.getuser()}",width= 300)
        self.campo_nome.pack(pady=(20,20))

        self.campo_senha = ctk.CTkEntry(self.aba_usuario, width=200, placeholder_text= "Digite a nova senha:", show="*").pack()

        self.resetar_senha = ctk.CTkButton(self.aba_usuario, text="Resetar senha", fg_color="red", hover_color="darkred")
        self.resetar_senha.pack(pady=(20, 20))


        # self.checbox_notificacoes = ctk.CTkCheckBox(self.aba_perfil, text= "Receber Notificações via E-mail?")
        # self.checbox_notificacoes.pack(pady=(20,20))

    def adicionar_log(self, mensagem):

        horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        mensagem_completa = f"[{horario}] {mensagem}"

        self.caixa_logs.configure(state="normal")

        self.caixa_logs.insert(
            "end",
            mensagem_completa + "\n"
        )

        self.caixa_logs.configure(state="disabled")

        self.caixa_logs.see("end")

    def enviar_log(self, mensagem):
        self.fila_logs.put(("log",mensagem))

    def enviar_progresso(self, valor):
        self.fila_logs.put(("progresso", valor))

    def enviar_status(self, mensagem):
        self.fila_logs.put(("status", mensagem))

    def verificar_logs(self):

        while not self.fila_logs.empty():

            tipo, valor = self.fila_logs.get()

            # =========================
            # LOG
            # =========================

            if tipo == "log":

                self.adicionar_log(valor)


            # =========================
            # PROGRESSO
            # =========================

            elif tipo == "progresso":

                self.barra_progresso.set(valor / 100)

                self.botao_progresso.configure(
                    text=f"Carregando... {valor:.0f}%"
                )


            # =========================
            # STATUS
            # =========================

            elif tipo == "status":

                if valor == "concluido":

                    self.barra_progresso.set(1)

                    self.botao_progresso.configure(
                        text="Relatório Emitido",
                        state="disabled"
                    )

                    self.botao_baixar_relatorio.configure(
                        state="normal",
                        fg_color="red"
                    )

                elif valor == "erro":

                    self.botao_progresso.configure(
                        text="Erro ao gerar relatório"
                    )

                    self.botao_baixar_relatorio.configure(
                        state="normal",
                        fg_color="red"
                    )

        self.after(100, self.verificar_logs)


    def iniciar_relatorio(self):

        if self.formato_arquivo.get() == 1:
            formato = "xlsx"
        else:
            formato = "csv"

        abrir_arquivo = bool(self.checbox_notificacoes.get())

        # =====================================
        # CRIA CONFIGURAÇÃO DO RELATÓRIO
        # =====================================

        config = {
            "formato": formato,
            "abrir_arquivo": abrir_arquivo
        }


        # Zera a barra
        self.barra_progresso.set(0)

        # Limpa os logs anteriores
        self.caixa_logs.configure(state="normal")
        self.caixa_logs.delete("1.0", "end")
        self.caixa_logs.configure(state="disabled")

        # Desabilita o botão
        self.botao_progresso.configure(text= "Carregando...", state="disabled")
        self.botao_baixar_relatorio.configure(state="disabled", fg_color="darkred")
        self.adicionar_log("Preparando relatório...")

        # Cria a thread
        thread = threading.Thread(
            target=gerar_relatorio,
            args=(
                self.enviar_log,
                self.enviar_progresso,
                self.enviar_status,
                config
                ),
                daemon=True
        )
        thread.start()


janela = Aplicativo()
janela.mainloop()