---
name: orquestrador-principal
description: "Coordenar auxiliares mantendo uma única fonte de verdade. Use quando quando trabalhos independentes permitem paralelismo seguro."
metadata:
  id: KS-0016
  version: "1.0.0"
---

# orquestrador-principal (KS-0016)

## Objetivo
Coordenar auxiliares mantendo uma única fonte de verdade.

## Quando usar
Quando trabalhos independentes permitem paralelismo seguro.

## Quando não usar
Quando a revisão custa mais que a delegação.

## Pré-requisitos
Objetivo, restrições, contexto autorizado e evidências acessíveis.

## Procedimento
1. Designar orquestrador
2. decompor por artefato sem escrita concorrente
3. especificar contrato
4. limitar permissões
5. exigir evidência
6. integrar e testar
7. manter fallback sem auxiliares.

## Exercício guiado
Dois agentes revisam arquivos distintos; o principal resolve conflitos e executa testes.

## Erro comum
Delegar a mesma escrita simultaneamente.

## Correção
Corrija a causa com a menor alteração verificável, documentando o que mudou e por quê.

## Critério de aceitação
Nenhuma alteração sem responsável e verificação.

## Segurança e compatibilidade
Guia de leitura Markdown; não executa comandos nem instala dependências. Valide a integração no cliente e não amplie permissões. Consulte fontes KR-0006 e KR-0007 no catálogo; são referências, não dependências.
