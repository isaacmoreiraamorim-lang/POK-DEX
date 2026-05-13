# importar interface gráfica
import customtkinter as ctk

# importar requests
import requests

# remover aviso SSL
import urllib3

# trabalhar com bytes da imagem
from io import BytesIO

# manipular a imagem em bytes
from PIL import Image

# importar backend
from backend import busca_pokemon


# desativar aviso SSL
urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)


# função do botão
def pesquisar():

    # pegar texto digitado
    nome = entrada.get()

    # chamar backend
    pokemon = busca_pokemon(nome)

    # verificar se encontrou pokemon
    if pokemon:

        # mostrar informações
        resultado.configure(

            text=

            f"Nome: {pokemon['nome']}\n"

            f"Altura: {pokemon['altura']} m\n"

            f"Peso: {pokemon['peso']} kg\n"

            f"Tipos: {', '.join(pokemon['tipos'])}"

        )

        # pegar URL da imagem
        imagem_url = pokemon["imagem"]

        # baixar imagem
        resposta_imagem = requests.get(#entra na URL e baixa a imagem em forma de bytes

            imagem_url,

            verify=False#não verificar 

        )

        # abrir imagem
        imagem = Image.open(#tranforma bytes em arquivo temporários pos image.open não abre bytes puros

            BytesIO(resposta_imagem.content)

        )

        # converter imagem
        imagem_ctk = ctk.CTkImage(#conversão em formato custom ctk

            light_image=imagem,#modo claro

            dark_image=imagem,

            size=(150, 150)#largura e altura

        )

        # colocar imagem na tela
        imagem_label.configure(#atualizar a tela

            image=imagem_ctk,#coloca imagem na tela

            text=""

        )

        # salvar imagem na memória
        imagem_label.image = imagem_ctk#quando a função acaba ela é apagada guardar a imagem dentro do label

    else:

        resultado.configure(

            text="Pokémon não encontrado"

        )


# aparência
ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")


# criar janela
app = ctk.CTk()

# tamanho da janela
app.geometry("400x550")

# título da janela
app.title("Pokédex")


# título principal
titulo = ctk.CTkLabel(

    app,

    text="POKÉDEX",

    font=("Arial", 28, "bold")

)

titulo.pack(pady=20)


# caixa de texto
entrada = ctk.CTkEntry(

    app,

    placeholder_text="Digite um Pokémon",

    width=250

)

entrada.pack(pady=20)


# botão
botao = ctk.CTkButton(

    app,

    text="Buscar Pokémon",

    command=pesquisar

)

botao.pack(pady=10)


# imagem do pokemon
imagem_label = ctk.CTkLabel(

    app,

    text=""

)

imagem_label.pack(pady=10)


# resultado
resultado = ctk.CTkLabel(

    app,

    text=""

)

resultado.pack(pady=20)


# loop da janela
app.mainloop()