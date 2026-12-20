---
name: qa-godot
description: "Verifica projetos Godot sem confundir teste automatizado, build e experiência real de jogo. Use quando existe uma alteração de cena, input, save ou exportação a validar."
metadata:
  id: KS-0004
  version: "1.0.0"
---

# qa-godot (KS-0004)

Verifica projetos Godot sem confundir teste automatizado, build e experiência real de jogo.

## Quando usar

Existe uma alteração de cena, input, save ou exportação a validar.

## Quando não usar

A pergunta é exclusivamente de lore ou design no papel.

## Pré-requisitos

Versão do motor, critérios de aceitação e perfil de teste isolado.

## Roteiro

1. Registre a versão e a build; verifique carregamento de cenas e sinais; teste controles, fluxos de erro e persistência com save isolado; faça playtest curto; registre casos e resultados separados.

## Exemplo guiado

Teste entrada numa sala, perda de vida e reinício sem sobrescrever saves reais.

**Evite:** Declarar que o combate está divertido apenas porque o jogo compilou.

**Se der errado:** Se a UI abrir mas não responder, examine foco e mapa de inputs na versão usada antes de trocar drivers.

## Como validar

Há evidência distinta de execução, regressões e observações do playtest.

## Compatibilidade e fontes

Pode ser lido manualmente em Markdown. Para integração automática, confirme suporte ao formato Agent Skills no cliente. Havendo conflito de instruções, não combine procedimentos incompatíveis nem amplie a autorização.

Veja KR-0004 nas [referências](../../catalog/referencias.md).
