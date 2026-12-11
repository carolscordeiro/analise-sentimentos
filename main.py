from src.analise_sentimentos import calcular_polaridade, classificar_sentimento

avaliacoes = [
    {"texto": "This phone is awesome!", "esperado": "positivo"},
    {"texto": "This product is terrible.", "esperado": "negativo"},
    {"texto": "The product is okay.", "esperado": "neutro"},
    {"texto": "The battery is disappointing.", "esperado": "negativo"}
]

acertos = 0

for avaliacao in avaliacoes:
    texto = avaliacao["texto"]
    esperado = avaliacao["esperado"]

    polaridade = calcular_polaridade(texto)
    sentimento = classificar_sentimento(polaridade)

    if sentimento == esperado:
        acertos += 1

    print("-" * 40)
    print("Texto:", texto)
    print("Polaridade:", polaridade)
    print("Esperado:", esperado)
    print("Previsto:", sentimento)

acuracia = (acertos / len(avaliacoes)) * 100

print("-" * 40)
print("Acertos:", acertos)
print("Total de avaliações:", len(avaliacoes))
print("Acurácia:", acuracia, "%")