import customtkinter as ctk
import getpass
import time


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")


class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Relatórios")
        self.geometry("900x600")

        #CRIAR DIVISÃO DA TELA
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0,weight=1)


        #PARTE LATERAL
        self.barra_lateral = ctk.CTkFrame(self, width= 200)
        self.barra_lateral.grid(row=0, column= 0, sticky="nswe")

        #PARTE PRINCIPAL
        self.janela_abas = ctk.CTkTabview(self, width= 400)
        self.janela_abas.grid(row=0, column=1, sticky="nswe", padx=10)

        self.janela_abas.add("Perfil")
        self.janela_abas.add("Preferencia")
        self.janela_abas.add("Dashboard")


        self.construir_abalateral()
        self.construir_abaperfil()
        self.construir_abapreferencias()
        self.construir_abasistema()
        

    def construir_abalateral(self):
        #para dar funcionalidade tem que passar uma função no parametro command = 
        self.titulo = ctk.CTkLabel(self.barra_lateral, text= "Relatórios", font=ctk.CTkFont(size= 24, weight='bold'))
        self.titulo.pack(pady= (30,5), padx=(20,20))

        self.subtitulo = ctk.CTkLabel(self.barra_lateral, text= "", font=ctk.CTkFont(size= 12, weight='bold'))
        self.subtitulo.pack(pady= (0,5), padx=(20,20))

        self.botao_principal = ctk.CTkButton(self.barra_lateral, text= "Relatorio 1", command=self.alternar_relatorio1)
        self.botao_principal.pack(pady=(30, 30), padx=(10, 10))

        self.botao_principal = ctk.CTkButton(self.barra_lateral, text= "Relatorio 2", command=self.alterar_relatorio2)
        self.botao_principal.pack(pady=(30, 30), padx=(10, 10))

        self.botao_principal = ctk.CTkButton(self.barra_lateral, text= "Relatorio 3",command=self.alterar_relatorio3)
        self.botao_principal.pack(pady=(30, 30), padx=(10, 10))

        self.switch_mododark = ctk.CTkSwitch(self.barra_lateral, text="Modo Escuro", command=self.mudar_modo_dark)
        self.switch_mododark.select()
        self.switch_mododark.pack(side="bottom") #command= ctk.set_appearance_mode("light")

        self.botao_principal = ctk.CTkButton(self.barra_lateral, text= "Usuário",command=self.alterar_usuario)
        self.botao_principal.pack(pady=(30, 30), padx=(10, 10), side= "bottom")


    def construir_abaperfil(self):
        self.aba_perfil = self.janela_abas.tab("Perfil")
        self.campo_nome = ctk.CTkEntry(self.aba_perfil, placeholder_text= "Digite o seu nome",width= 300)
        self.campo_nome.pack(pady=(20,20))

        self.nivel_usuario = ctk.IntVar(value=0)
        self.radio_label = ctk.CTkLabel(self.aba_perfil, text= "Nível do Usuário")
        self.radio_basico = ctk.CTkRadioButton(self.aba_perfil, text= "Básico", variable=self.nivel_usuario, value=1)
        self.radio_admin = ctk.CTkRadioButton(self.aba_perfil, text= "Admin", variable=self.nivel_usuario, value=2)
        self.radio_label.pack()
        self.radio_basico.pack(pady=(0,10))
        self.radio_admin.pack()

        self.checbox_notificacoes = ctk.CTkCheckBox(self.aba_perfil, text= "Receber Notificações via E-mail?")
        self.checbox_notificacoes.pack(pady=(20,20))

        self.botao_salvarperfil = ctk.CTkButton(self.aba_perfil, text="Baixar Relatorio", fg_color="red", hover_color="darkred", command=self.salvar_perfil)
        self.botao_salvarperfil.pack(pady=(20, 20))


    def construir_abapreferencias(self):
        self.aba_preferencia = self.janela_abas.tab("Preferencia")
        self.label_idiomas = ctk.CTkLabel(self.aba_preferencia, text="Selecione o Idioma:")
        self.label_idiomas.pack(pady=(20, 5))

        self.menu_idiomas = ctk.CTkOptionMenu(self.aba_preferencia, values=["Português", "Inglês", "Espanhol"])
        self.menu_idiomas.pack(pady=(5,10))

        self.label_volume = ctk.CTkLabel(self.aba_preferencia, text="Volume do Sistema")
        self.label_volume.pack(pady=(30,5))

        self.slider_volume = ctk.CTkSlider(self.aba_preferencia, from_=0, to=100, command=self.atualizar_volume)
        self.slider_volume.set(50)
        self.slider_volume.pack(pady=(5,5))

        self.label_valor_volume = ctk.CTkLabel(self.aba_preferencia, text="50%")
        self.label_valor_volume.pack()


    def construir_abasistema(self): #aba dashboard
        self.aba_sistema = self.janela_abas.tab("Dashboard")

        self.label_teste = ctk.CTkLabel(self.aba_sistema, text="Testar Carregamento do Sistema", font=ctk.CTkFont(family="Arial", size=16))
        self.label_teste.pack(pady=(30,30))

        self.barra_progresso = ctk.CTkProgressBar(self.aba_sistema,
                                                  width=400)
        self.barra_progresso.pack(pady=(10,10))
        self.barra_progresso.set(0)

        self.botao_progresso = ctk.CTkButton(self.aba_sistema, text="Iniciar Carregamento", command=self.carregar)
        self.botao_progresso.pack(pady= (5,5))


    def ir_para_dashboard(self):
        self.janela_abas.set("Dashboard")

    def mudar_modo_dark(self):
        if self.switch_mododark.get() == 1:
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")

    def salvar_perfil(self):
        nome = self.campo_nome.get()
        nivel = ""
        if self.nivel_usuario.get() == 2:
            nivel= "Admin"
        else:
            nivel = "Básico"
        
        receber_notificacoes = self.checbox_notificacoes.get()

        print(f"Nome: {nome},\n Nível: {nivel},\n Notificações: {receber_notificacoes}")

        self.titulo.configure(text= f"{nome} APP")
        self.subtitulo.configure(text= f"{nivel}")

    def atualizar_volume(self, novo_valor_volume):
        self.label_valor_volume.configure(text=f"{novo_valor_volume:.0f}%")

    def carregar(self):
        self.botao_progresso.configure(text= "Carregando...", fg_color="darkgreen", hover_color="darkgreen" )
        for i in range(100):
            time.sleep(0.1)
            self.barra_progresso.set((i + 3)/100)
            self.update()
        self.botao_progresso.configure(text="Iniciar Carregamento")
        self.update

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

    def alterar_relatorio3(self):
        self.janela_abas = ctk.CTkTabview(self, width= 400)
        self.janela_abas.grid(row=0, column=1, sticky="nswe", padx=10)

        self.janela_abas.add("Relatorio 3 1")
        self.janela_abas.add("Relatorio 2")
        self.janela_abas.add("Relatorio 3")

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



janela = Aplicativo()
janela.mainloop()