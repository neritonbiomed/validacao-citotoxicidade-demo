"""
Análise de citotoxicidade a partir de ensaio MTT.

Lê os dados brutos de absorbância (triplicatas), calcula a média por
condição, desconta o branco e calcula o % de viabilidade celular em
relação ao controle negativo (células saudáveis, sem tratamento).
"""

import pandas as pd


def calcular_viabilidade(caminho_csv: str) -> pd.DataFrame:
    df = pd.read_csv(caminho_csv)

    medias = df.groupby(["condicao", "concentracao_ug_ml"])["absorbancia"].mean().reset_index()

    branco = medias.loc[medias["condicao"] == "branco", "absorbancia"].values[0]
    controle_negativo = medias.loc[medias["condicao"] == "controle_negativo", "absorbancia"].values[0]

    medias["absorbancia_corrigida"] = medias["absorbancia"] - branco
    denominador = controle_negativo - branco

    medias["viabilidade_pct"] = (medias["absorbancia_corrigida"] / denominador) * 100

    return medias


if __name__ == "__main__":
    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    resultado.to_csv("resultados_viabilidade.csv", index=False)
    print(resultado)