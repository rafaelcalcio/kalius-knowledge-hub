---
name: orquestracao-de-agentes
description: "Escolhe quando delegar tarefas pequenas e como comparar qualidade, tempo e custo de execução. Use quando etapas independentes têm critérios verificáveis e a delegação pode economizar trabalho."
metadata:
  id: KS-0006
  version: "1.0.0"
---

# orquestracao-de-agentes (KS-0006)

Escolhe quando delegar tarefas pequenas e como comparar qualidade, tempo e custo de execução.

## Quando usar

Etapas independentes têm critérios verificáveis e a delegação pode economizar trabalho.

## Quando não usar

A tarefa é curta, exige dados privados sem autorização ou vai custar mais revisão que execução.

## Pré-requisitos

Tarefa delimitada, dados sintéticos ou autorizados e gabarito de referência.

## Roteiro

1. Compare primeiro solução determinística, agente único e agente com auxiliar.
2. Defina saída, limites e privacidade.
3. Delegue apenas pacotes independentes.
4. Verifique cada resultado antes de integrar; reporte custo observado e o que não é medível.

## Exemplo guiado

Compare classificação de dez títulos fictícios, com gabarito, tempo de revisão e taxa de acerto.

**Evite:** Alegar economia de franquia só porque a chamada auxiliar não teve cobrança externa.

**Se der errado:** Se o roteador não informar o modelo efetivo, registre como desconhecido; se o auxiliar falhar, retome no orquestrador.

## Como validar

O teste tem gabarito, medidas comparáveis e não exige expor dados reais.

## Compatibilidade e fontes

Pode ser lido manualmente em Markdown. Para integração automática, confirme suporte ao formato Agent Skills no cliente. Havendo conflito de instruções, não combine procedimentos incompatíveis nem amplie a autorização.

Veja KR-0001 nas [referências](../../catalog/referencias.md).
