# Validação de Citotoxicidade — Análise de Ensaio MTT

Mini-projeto demonstrativo desenvolvido como parte da preparação para a seleção de Iniciação Científica no *Instituto Carlos Chagas (Fiocruz-PR), para o projeto de integração entre as plataformas **ToxiciTool* e *SAEDC*.

O objetivo é demonstrar, na prática, o fluxo de trabalho proposto para o projeto: uso de ferramentas de desenvolvimento (Git, Docker, CI/CD) combinado com validação biológica rigorosa dos resultados.

## O que o script faz

src/analise_citotoxicidade.py lê o CSV de um ensaio de MTT (triplicatas), calcula a média de cada condição, desconta o branco, calcula o *% de viabilidade celular* em relação ao controle negativo e salva o resultado em resultados_viabilidade.csv.

## Fundamentação biológica

- *Controle negativo (CN):* células saudáveis, sem tratamento → 100% de viabilidade.
- *Controle positivo (CP):* morte celular induzida → 0% de viabilidade.
- *Curva dose-resposta:* concentrações crescentes do composto testado (12.5 a 100 µg/mL).

O dataset sintético foi construído deliberadamente para validar o script: a concentração de 50 µg/mL retorna exatamente 50% de viabilidade, ponto equivalente a um CC₅₀ teórico — uma resposta conhecida e óbvia, usada como controle de qualidade da análise.

## Como executar (via Docker)

```bash
docker build -t citotoxicidade-demo .
docker run --rm citotoxicidade-demo