"""
Testes de validação do script de análise de citotoxicidade.

Verifica três pontos-chave de controle de qualidade:
- Controle negativo deve dar 100% de viabilidade
- Controle positivo deve dar 0% de viabilidade
- A concentração de 50 ug/mL deve dar exatamente 50% (ponto de controle do dataset sintético)
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from analise_citotoxicidade import calcular_viabilidade, calcular_ic50

def test_controle_negativo_eh_100_por_cento():
    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    linha = resultado[resultado["condicao"] == "controle_negativo"]
    assert round(linha["viabilidade_pct"].values[0], 1) == 100.0


def test_controle_positivo_eh_0_por_cento():
    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    linha = resultado[resultado["condicao"] == "controle_positivo"]
    assert round(linha["viabilidade_pct"].values[0], 1) == 0.0


def test_concentracao_50_eh_50_por_cento():
    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    linha = resultado[(resultado["condicao"] == "amostra") & (resultado["concentracao_ug_ml"] == 50)]
    assert round(linha["viabilidade_pct"].values[0], 1) == 50.0

def test_ic50_proximo_de_50():
    resultado = calcular_viabilidade("data/ensaio_mtt.csv")
    curva = calcular_ic50(resultado)
    assert 40 <= curva["ic50"] <= 60