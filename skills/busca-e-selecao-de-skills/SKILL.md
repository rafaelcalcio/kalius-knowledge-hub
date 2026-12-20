---
name: busca-e-selecao-de-skills
description: "Pesquisar e selecionar skills de forma verificável e econômica. Use quando quando o agente precisa encontrar uma capacidade externa."
metadata:
  id: KS-0021
  version: "1.0.0"
---

# busca-e-selecao-de-skills (KS-0021)

## Objetivo
Pesquisar e selecionar skills de forma verificável e econômica.

## Quando usar
Quando o agente precisa encontrar uma capacidade externa.

## Quando não usar
Quando uma skill local comprovada já resolve.

## Pré-requisitos
Objetivo, restrições, contexto autorizado e evidências acessíveis.

## Procedimento
1. Consultar catálogo por categoria
2. comparar origem, manutenção, licença, requisitos, permissões, popularidade e adequação
3. revisar scripts/hooks
4. recomendar menor conjunto
5. não instalar automaticamente.

## Exercício guiado
Comparar duas skills de revisão de código e justificar escolha por risco.

## Erro comum
Usar estrelas como prova de segurança ou qualidade.

## Correção
Corrija a causa com a menor alteração verificável, documentando o que mudou e por quê.

## Critério de aceitação
Escolha documentada com alternativa e limitações.

## Segurança e compatibilidade
Guia de leitura Markdown; não executa comandos nem instala dependências. Valide a integração no cliente e não amplie permissões. Consulte fontes KR-0006 e KR-0007 no catálogo; são referências, não dependências.
