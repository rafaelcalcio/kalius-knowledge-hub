---
name: pesquisa-verificavel
description: "Localiza fontes primárias e separa evidência, inferência e lacunas em perguntas técnicas. Use quando a decisão depende de versões, regras ou comportamento que pode ter mudado."
metadata:
  id: KS-0002
  version: "1.0.0"
---

# pesquisa-verificavel (KS-0002)

Localiza fontes primárias e separa evidência, inferência e lacunas em perguntas técnicas.

## Quando usar

A decisão depende de versões, regras ou comportamento que pode ter mudado.

## Quando não usar

O material fornecido já responde integralmente e não exige validação externa.

## Pré-requisitos

Uma pergunta testável e acesso às fontes pertinentes.

## Roteiro

1. Divida a pergunta em afirmações verificáveis.
2. Localize documentação primária na versão do ambiente.
3. Anote data, trecho aplicável e divergências.
4. Faça a checagem mínima que confirme o ponto decisivo.

## Exemplo guiado

Para recomendar uma ferramenta, compare requisitos da documentação com a versão realmente instalada.

**Evite:** Usar a data de publicação como se fosse a versão do programa.

**Se der errado:** Quando fontes divergem, prefira a referência específica da versão; sem prova, não conclua compatibilidade.

## Como validar

Cada afirmação decisiva tem fonte direta ou vem rotulada como hipótese.

## Compatibilidade e fontes

Pode ser lido manualmente em Markdown. Para integração automática, confirme suporte ao formato Agent Skills no cliente. Havendo conflito de instruções, não combine procedimentos incompatíveis nem amplie a autorização.

Veja KR-0001 nas [referências](../../catalog/referencias.md).
