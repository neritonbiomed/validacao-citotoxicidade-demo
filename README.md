# Validação de Citotoxicidade — Análise de Ensaio MTT

Mini-projeto demonstrativo desenvolvido como parte da preparação para a seleção de Iniciação Científica no *Instituto Carlos Chagas (Fiocruz-PR), para o projeto de integração entre as plataformas **ToxiciTool* e *SAEDC*.

O objetivo é demonstrar, na prática, o fluxo de trabalho proposto para o projeto: uso de ferramentas de desenvolvimento (Git, Docker, CI/CD) combinado com validação biológica rigorosa dos resultados.

## O que o script faz

src/analise_citotoxicidade.py lê o CSV de um ensaio de MTT (triplicatas), calcula a média de cada condição, desconta o branco, calcula o *% de viabilidade celular* em relação ao controle negativo e salva o resultado em resultados_viabilidade.csv.

Em seguida, ajusta uma *curva dose-resposta de 4 parâmetros (4PL)* aos dados e calcula o *IC50*: a concentração do composto que reduz a viabilidade celular para 50%.

## Fundamentação biológica

- *Controle negativo (CN):* células saudáveis, sem tratamento → 100% de viabilidade.
- *Controle positivo (CP):* morte celular induzida → 0% de viabilidade.
- *Curva dose-resposta:* concentrações crescentes do composto testado (6.25 a 400 µg/mL).
- *IC50:* métrica central de citotoxicidade — a concentração que mata metade da população celular. É calculado seguindo o espírito da *OECD Guideline nº 129*, a mesma referência metodológica usada pela plataforma SAEDC (que, a partir do IC50, prediz o LD50 por modelos de regressão do Registry of Cytotoxicity).

O dataset sintético inclui um ponto de controle conhecido: a concentração de 50 µg/mL retorna exatamente 50% de viabilidade, usado para validar tanto o cálculo de viabilidade quanto o ajuste da curva de IC50.

## Como executar (via Docker)

```bash
docker build -t citotoxicidade-demo .
docker run --rm citotoxicidade-demo