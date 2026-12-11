from textblob import TextBlob


def calcular_polaridade(texto):
    blob = TextBlob(texto)
    return blob.sentiment.polarity


def classificar_sentimento(polaridade):
    if polaridade > 0.1:
        return "positivo"
    elif polaridade < -0.1:
        return "negativo"
    else:
        return "neutro"