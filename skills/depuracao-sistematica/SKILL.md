---
name: depuracao-sistematica
description: "Investigar causa raiz antes de alterar código. Use quando quando há bug reproduzível ou regressão."
metadata:
  id: KS-0018
  version: "1.0.0"
---

# depuracao-sistematica (KS-0018)

## Objetivo
Investigar causa raiz antes de alterar código.

## Quando usar
Quando há bug reproduzível ou regressão.

## Quando não usar
Quando não há falha observada.

## Pré-requisitos
Objetivo, restrições, contexto autorizado e evidências acessíveis.

## Procedimento
1. Reproduzir
2. registrar ambiente
3. formular hipóteses concorrentes
4. isolar variável
5. obter logs
6. escrever teste de regressão
7. corrigir minimamente
8. reexecutar.

## Exercício guiado
Botão não responde: conferir foco, evento e estado antes de refatorar UI.

## Erro comum
Modificar vários subsistemas ao mesmo tempo.

## Correção
Corrija a causa com a menor alteração verificável, documentando o que mudou e por quê.

## Critério de aceitação
Teste falha antes e passa depois, sem regressões.

## Segurança e compatibilidade
Guia de leitura Markdown; não executa comandos nem instala dependências. Valide a integração no cliente e não amplie permissões. Consulte fontes KR-0006 e KR-0007 no catálogo; são referências, não dependências.
