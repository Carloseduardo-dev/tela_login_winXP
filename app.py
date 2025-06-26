import customtkinter as ctk
import winsound

# Configurar aparência
ctk.set_appearance_mode("light")

# Crianção de janela principal
app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("400x350")
app.configure(fg_color="#ECE9D8")
app.resizable(False,False)

# TOPO COM GRADIENTE DINÂMICO
topo = ctk.CTkCanvas(app, height=90, bg="#ECE9D8", highlightthickness=0)
topo.pack(fill="x")

def desenhar_gradiente(event=None):
    topo.delete("all")
    largura = app.winfo_width()
    for i in range(largura):
        r = 12 + int((49 - 12) * i / largura)
        g = 25 + int((106 - 25) * i / largura)
        b = 65 + int((197 - 65) * i / largura)
        cor = f'#{r:02x}{g:02x}{b:02x}'
        topo.create_line(i, 0, i, 60, fill=cor)

    topo.create_text(largura // 2, 30,
                     text="Sistema de Login",
                     fill="white",
                     font=("MS Sans Serif", 18, "bold"))

# Chamar sempre que a janela for redimensionada
app.bind("<Configure>", desenhar_gradiente)

# Criação dos campos
#Label
label_usuario = ctk.CTkLabel(app,
        text="USUÁRIO",
         font=("MS Sans Serif",15, "bold"))      
label_usuario.pack(pady=5)

#Entry
campo_usuario = ctk.CTkEntry(app,
        placeholder_text="Digite seu usuário",
        font=("MS Sans Serif",14),
        fg_color="#000000",
        text_color="#FBFF0B",
        corner_radius=1)
campo_usuario.pack(pady=5)
#Label
label_senha = ctk.CTkLabel(app,
        text="SENHA",
        font=("MS Sans Serif",15, "bold"))
label_senha.pack(pady=5)
#Entry
campo_senha = ctk.CTkEntry(app,
        placeholder_text="Digite sua senha",
        font=("MS Sans Serif",14),
        fg_color="#000000",
        text_color="#FBFF0B",
        show="*",
        corner_radius=1)
campo_senha.pack(pady=5)

# Criação das funções de funcionalindades
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == "admin" and senha == "123":

        winsound.MessageBeep(winsound.MB_ICONASTERISK)
        sucesso = ctk.CTkToplevel(app)
        sucesso.geometry("250x150")
        sucesso.title("Login Realizado")
        sucesso.resizable(False,False)
        sucesso.grab_set()
        #
        sucesso.update_idletasks()
        x = (sucesso.winfo_screenwidth() // 2) - (250 // 2)
        y = (sucesso.winfo_screenheight() // 2) - (150 // 2)
        sucesso.geometry(f"250x150+{x}+{y}")
        #
        ctk.CTkLabel(sucesso,
                text='SUCESSO\nLogin realizado com êxito!',
                text_color="#2F7C1E",
                font=("MS Sans Serif", 16),
                fg_color="#090909",
                corner_radius=1,
                justify="center"
        ).pack(padx=20,pady=(20,10),fill="both",expand=True)
        #
        campo_usuario.delete(0, 'end')
        campo_senha.delete(0, 'end')
        #
        ctk.CTkButton(sucesso,
                text="OK",
                text_color="#FFFFFF",
                font=("MS Sans Serif", 14),
                fg_color="#0C1941",
                corner_radius=1,
                hover_color="#120E24",
                width=80,
                height=35,
                command=sucesso.destroy).pack(pady=(0,20))
        
    else:
        winsound.MessageBeep(winsound.MB_ICONHAND)
        erro = ctk.CTkToplevel(app)
        erro.geometry("250x150")
        erro.title("Erro de Login")
        erro.resizable(False,False)
        erro.grab_set()
        #
        erro.update_idletasks()
        x = (erro.winfo_screenwidth() // 2) - (250 // 2)
        y = (erro.winfo_screenheight() // 2) - (150 // 2)
        erro.geometry(f"250x150+{x}+{y}")
        #
        ctk.CTkLabel(erro,
                text='ERRO\nCredenciais inválidas',
                text_color="#FF0000",
                font=("MS Sans Serif", 16),
                fg_color="#090909",
                corner_radius=1,
                justify="center"
        ).pack(padx=20,pady=(20,10),fill="both",expand=True)

        ctk.CTkButton(erro,
                text="OK",
                text_color="#FFFFFF",
                font=("MS Sans Serif", 14),
                fg_color="#0C1941",
                corner_radius=1,
                hover_color="#120E24",
                width=80,
                height=35,
                command=erro.destroy).pack(pady=(0,20))
                
#Button
botao_login = ctk.CTkButton(app, text="LOGIN",
        fg_color="#0C1941",
        font=("MS Sans Serif",15),
        corner_radius=1,
        hover_color="#120E24",
        command=validar_login
        )
botao_login.pack(pady=10)

app.bind('<Return>', lambda event: validar_login())
# Iniciar aplicação
app.mainloop()