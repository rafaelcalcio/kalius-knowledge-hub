---
name: modernizacao-criteriosa
description: "Atualizar técnicas antigas sem perder valor nem compatibilidade. Use quando quando uma ferramenta ou skill pode estar desatualizada."
metadata:
  id: KS-0020
  version: "1.0.0"
---

# modernizacao-criteriosa (KS-0020)

## Objetivo
Atualizar técnicas antigas sem perder valor nem compatibilidade.

## Quando usar
Quando uma ferramenta ou skill pode estar desatualizada.

## Quando não usar
Quando não há evidência de obsolescência.

## Pré-requisitos
Objetivo, restrições, contexto autorizado e evidências acessíveis.

## Procedimento
1. Identificar versão e manutenção
2. localizar substituto oficial
3. mapear funcionalidades
4. avaliar licença, riscos, migração e rollback
5. preservar referência histórica com status.

## Exercício guiado
Converter instruções antigas de API em procedimento agnóstico à versão com checagem oficial.

## Erro comum
Trocar tecnologia apenas por novidade.

## Correção
Corrija a causa com a menor alteração verificável, documentando o que mudou e por quê.

## Critério de aceitação
Comparação antes/depois e teste de equivalência.

## Segurança e compatibilidade
Guia de leitura Markdown; não executa comandos nem instala dependências. Valide a integração no cliente e não amplie permissões. Consulte fontes KR-0006 e KR-0007 no catálogo; são referências, não dependências.
