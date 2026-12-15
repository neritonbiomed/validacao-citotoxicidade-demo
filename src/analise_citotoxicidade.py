"""
Análise de citotoxicidade a partir de ensaio MTT.

Lê os dados brutos de absorbância (triplicatas), calcula a média por
condição, desconta o branco e calcula o % de viabilidade celular em
relação ao controle negativo (células saudáveis, sem tratamento).
"""

import pandas as pd
from scipy.optimize import curve_fit

def calcular_viabilidade(caminho_csv: str) -> pd.DataFrame:
    df = pd.read_csv(caminho_csv)

    medias = df.groupby(["condicao", "concentracao_ug_ml"])["absorbancia"].mean().reset_index()

    branco = medias.loc[medias["condicao"] == "branco", "absorbancia"].values[0]
    controle_negativo = medias.loc[medias["condicao"] == "controle_negativo", "absorbancia"].values[0]

    medias["absorbancia_corrigida"] = medias["absorbancia"] - branco
    denominador = controle_negativo - branco

    medias["viabilidade_pct"] = (medias["absorbancia_corrigida"] / denominador) * 100

    return medias


def calcular_ic50(medias: pd.DataFrame) -> dict:
    """
    Ajusta uma curva dose-resposta de 4 parâmetros (4PL), no espírito da
    OECD Guideline nº 129, e calcula o IC50: a concentração que reduz a
    viabilidade celular para 50%.
    """
    dados_curva = medias[medias["condicao"].isin(["amostra", "controle_negativo"])].copy()
    dados_curva.loc[dados_curva["condicao"] == "controle_negativo", "concentracao_ug_ml"] = 0

    x = dados_curva["concentracao_ug_ml"].values
    y = dados_curva["viabilidade_pct"].values

    def modelo_4pl(x, topo, base, ic50, inclinacao):
        return base + (topo - base) / (1 + (x / ic50) ** inclinacao)

    chute_inicial = [100, 0, 50, 1]
    parametros, _ = curve_fit(modelo_4pl, x, y, p0=chute_inicial)
    topo, base, ic50, inclinacao = parametros

    return {"topo": topo, "base": base, "ic50": ic50, "inclinacao": inclinacao}


if __name__ == "__main__":

    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    resultado.to_csv("resultados_viabilidade.csv", index=False)
    print(resultado)

    curva = calcular_ic50(resultado)
    print(f"\nIC50 estimado: {curva['ic50']:.2f} ug/mL")