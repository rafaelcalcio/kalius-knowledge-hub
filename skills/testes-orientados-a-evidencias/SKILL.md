---
name: testes-orientados-a-evidencias
description: "Projetar testes que diferenciem execução, resultado e qualidade. Use quando quando a entrega precisa de comprovação."
metadata:
  id: KS-0019
  version: "1.0.0"
---

# testes-orientados-a-evidencias (KS-0019)

## Objetivo
Projetar testes que diferenciem execução, resultado e qualidade.

## Quando usar
Quando a entrega precisa de comprovação.

## Quando não usar
Quando um teste é inviável e a limitação deve ser declarada.

## Pré-requisitos
Objetivo, restrições, contexto autorizado e evidências acessíveis.

## Procedimento
1. Definir oráculo, casos positivos/negativos, bordas, ambiente, logs, resultados, cobertura e pendências
2. distinguir teste automatizado de avaliação humana.

## Exercício guiado
Validar índice JSON e conferir navegação manual de documentação.

## Erro comum
Declarar sucesso apenas porque o comando terminou.

## Correção
Corrija a causa com a menor alteração verificável, documentando o que mudou e por quê.

## Critério de aceitação
Relatório reproduzível com resultado observado e esperado.

## Segurança e compatibilidade
Guia de leitura Markdown; não executa comandos nem instala dependências. Valide a integração no cliente e não amplie permissões. Consulte fontes KR-0006 e KR-0007 no catálogo; são referências, não dependências.
