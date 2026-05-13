import requests
import urllib3


# remover aviso SSL
urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)


# função buscar pokemon
def busca_pokemon(nome):

    # remover espaços e deixar minúsculo
    nome = nome.strip().lower()

    # URL da API
    url = f"https://pokeapi.co/api/v2/pokemon/{nome}"

    # requisição da API
    resposta = requests.get(

        url,

        verify=False

    )

    # verificar se encontrou pokemon
    if resposta.status_code == 200:

        # transformar JSON em dicionário
        dados = resposta.json()

        # retornar dados
        return {

            "nome": dados["name"].capitalize(),

            "altura": dados["height"] / 10,

            "peso": dados["weight"] / 10,

            "imagem": dados["sprites"]["front_default"],

            "tipos": [

                tipo["type"]["name"]

                for tipo in dados["types"]

            ]

        }

    else:

        return None#retornar nada