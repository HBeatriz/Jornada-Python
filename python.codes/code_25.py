# Um prototipo de chatbot sobre história da moda, marcas e estilos.

import unicodedata
import re


# Contexto da conversa
contexto = {
    "tema": None,
    "detalhe": None,
    "etapa": 0
}


def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        caractere for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )
    texto = re.sub(r"[^\w\s]", "", texto)
    return " ".join(texto.split())


# História da moda
def historia_moda():
    return (
        "A história da moda acompanha a evolução das sociedades. "
        "No Egito Antigo, o linho era muito utilizado nas roupas. "
        "Na Idade Média, as vestimentas refletiam a posição social. "
        "Durante o Renascimento, as roupas ganharam mais detalhes "
        "e ornamentação. Com o tempo, a moda passou a expressar "
        "identidade, cultura e personalidade."
    )


# História das marcas
def historia_marca(marca):
    marcas = {
        "chanel": (
            "A Chanel foi fundada por Gabrielle 'Coco' Chanel, em 1910, "
            "em Paris. A marca ajudou a transformar a moda feminina, "
            "valorizando a simplicidade, o conforto e a elegância."
        ),
        "gucci": (
            "A Gucci foi fundada por Guccio Gucci, em 1921, na Itália. "
            "A marca ficou conhecida por seus artigos de couro, "
            "acessórios e produtos de luxo."
        ),
        "prada": (
            "A Prada foi fundada por Mario Prada, em 1913, na Itália. "
            "Começou com artigos de couro e se tornou uma referência "
            "internacional de moda e design."
        ),
        "dior": (
            "A Dior foi fundada por Christian Dior, em 1946. "
            "Em 1947, apresentou o New Look, conhecido pela cintura "
            "marcada e pelas saias volumosas."
        ),
        "nike": (
            "A Nike surgiu em 1964 como Blue Ribbon Sports, fundada "
            "por Phil Knight e Bill Bowerman. Em 1971, adotou o nome "
            "Nike e se tornou uma das maiores marcas esportivas."
        )
    }

    return marcas.get(
        marca,
        "Ainda não tenho informações sobre essa marca."
    )


# Descrição dos estilos
def falar_sobre_estilo(estilo):
    estilos = {
        "classico": (
            "O estilo clássico valoriza a elegância e as peças "
            "atemporais, como blazers, camisas e calças de alfaiataria. "
            "Gostaria de conhecer dicas para adotar esse estilo?"
        ),
        "moderno": (
            "O estilo moderno costuma explorar cortes atuais, "
            "linhas simples e combinações contemporâneas. "
            "Gostaria de conhecer dicas para adotar esse estilo?"
        ),
        "despojado": (
            "O estilo despojado prioriza conforto e praticidade, "
            "com jeans, camisetas e tênis. Gostaria de aprender "
            "a combinar essas peças?"
        ),
        "boho": (
            "O estilo boho mistura referências boêmias, peças fluidas, "
            "estampas e acessórios marcantes. Gostaria de conhecer "
            "dicas para montar um visual boho?"
        ),
        "punk": (
            "O estilo punk ganhou força nos anos 1970 e expressa "
            "rebeldia por meio de jaquetas, correntes, botas e "
            "peças personalizadas. Gostaria de conhecer formas "
            "de incorporar esse estilo ao seu visual?"
        )
    }

    return estilos.get(estilo, "Não conheço esse estilo ainda.")


# Continuação da conversa sobre cada estilo
def continuar_sobre_estilo(estilo, etapa):
    detalhes = {
        "classico": [
            "Experimente combinar um blazer, uma camisa neutra "
            "e uma calça de alfaiataria. Marcas como Ralph Lauren "
            "e Burberry são referências desse universo. Quer mais dicas?",
            "Invista em cores neutras, peças de bom caimento e "
            "sapatos versáteis. Você também pode usar acessórios "
            "discretos. Quer conhecer outro estilo?"
        ],
        "moderno": [
            "Comece com peças de linhas simples, cores neutras "
            "e cortes atuais. Marcas como COS e Uniqlo oferecem "
            "referências desse visual. Quer mais dicas?",
            "Combine uma calça de corte reto, uma camiseta básica "
            "e um tênis minimalista. Experimente adicionar uma peça "
            "diferente para destacar o visual. Quer conhecer outro estilo?"
        ],
        "despojado": [
            "Jeans, camiseta e tênis formam uma combinação versátil. "
            "Você pode mudar o visual com sobreposições e acessórios. "
            "Quer mais dicas?",
            "Experimente combinar peças confortáveis com cores "
            "e estampas diferentes. O importante é adaptar o visual "
            "à sua rotina. Quer conhecer outro estilo?"
        ],
        "boho": [
            "Vestidos fluidos, saias longas, bolsas artesanais "
            "e acessórios são boas opções para começar. Quer mais dicas?",
            "Misture texturas, estampas e acessórios sem perder "
            "a harmonia do conjunto. Quer conhecer outro estilo?"
        ],
        "punk": [
            "Você pode começar com uma camiseta estampada, botas "
            "e uma jaqueta. Correntes e patches também ajudam "
            "a compor o visual. Quer mais dicas?",
            "Customize roupas antigas com patches, aplicações "
            "e acessórios. Assim, você cria um visual pessoal "
            "sem precisar comprar tudo novo. Quer conhecer outro estilo?"
        ]
    }

    etapas = detalhes.get(estilo, [])

    if etapa < len(etapas):
        return etapas[etapa]

    return (
        "Já exploramos algumas ideias desse estilo! "
        "Quer conversar sobre outro estilo, uma marca ou a história da moda?"
    )


# Respostas do chatbot
def responder_usuario(mensagem):
    global contexto

    mensagem = normalizar(mensagem)

    if not mensagem:
        return "Digite uma pergunta para começarmos!"

    afirmativas = {
        "sim", "claro", "gostaria", "com certeza",
        "sim por favor", "quero", "quero saber mais",
        "pode ser", "vamos", "continue"
    }

    negativas = {
        "nao", "nao obrigado", "nao obrigada",
        "talvez depois", "agora nao"
    }

    # Continua a conversa quando o usuário aceita
    if mensagem in afirmativas:
        if contexto["tema"] == "estilo":
            estilo = contexto["detalhe"]
            resposta = continuar_sobre_estilo(
                estilo, contexto["etapa"]
            )
            contexto["etapa"] += 1
            return resposta

        return (
            "Claro! Pergunte sobre um estilo, uma marca "
            "ou a história da moda."
        )

    # Encerra o assunto atual quando o usuário recusa
    if mensagem in negativas:
        contexto = {"tema": None, "detalhe": None, "etapa": 0}
        return "Tudo bem! Sobre o que você gostaria de conversar?"

    # Identifica marcas
    marcas = ["chanel", "gucci", "prada", "dior", "nike"]

    for marca in marcas:
        if marca in mensagem.split():
            contexto = {"tema": None, "detalhe": None, "etapa": 0}
            return historia_marca(marca)

    # Identifica estilos
    estilos = ["classico", "moderno", "despojado", "boho", "punk"]

    for estilo in estilos:
        if estilo in mensagem.split():
            contexto = {
                "tema": "estilo",
                "detalhe": estilo,
                "etapa": 0
            }
            return falar_sobre_estilo(estilo)

    # Identifica perguntas sobre a história da moda
    if "historia" in mensagem or "moda" in mensagem:
        contexto = {"tema": None, "detalhe": None, "etapa": 0}
        return historia_moda()

    # Resposta padrão
    return (
        "Ainda não entendi sua pergunta. Você pode perguntar "
        "sobre Chanel, Gucci, Prada, Dior, Nike, história da moda "
        "ou estilos como clássico, moderno, despojado, boho e punk."
    )


# Programa principal
def chatbot_moda():
    print("=" * 45)
    print("       BEM-VINDO AO CHATBOT DE MODA!")
    print("=" * 45)
    print("Converse sobre estilos, marcas e história da moda.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        mensagem = input("Você: ")
        comando = normalizar(mensagem)

        if comando in {"sair", "tchau", "adeus", "encerrar"}:
            print("Chatbot: Foi ótimo conversar com você! Até mais!")
            break

        resposta = responder_usuario(mensagem)
        print(f"\nChatbot: {resposta}\n")


if __name__ == "__main__":
    chatbot_moda()
