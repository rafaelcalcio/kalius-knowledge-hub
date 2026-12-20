---
name: auditoria-de-entregas
description: "Transforme uma definição vaga de pronto em checagens auditáveis e proporcionais ao risco."
metadata:
  id: KS-0009
  version: "1.0.0"
---

# auditoria-de-entregas (KS-0009)

Transforme uma definição vaga de pronto em checagens auditáveis e proporcionais ao risco.

## Quando usar e quando não usar

Use quando o resultado puder ser comparado com um critério objetivo. Evite se a tarefa for trivial, estiver fora do escopo, ou se depender de acesso ainda não confirmado.

## Pré-requisitos e procedimento

Defina o ambiente, o objetivo observável e a fonte de referência. Verifique permissões antes de alterações ou instalação.

Não use nota subjetiva como prova. Classifique cada critério como aprovado, reprovado, bloqueado ou não executado e associe a evidência.

## Exercício

Para um catálogo, verifique links internos, IDs únicos, JSON válido, visibilidade e ausência de arquivos privados; não diga que testou a instalação se só conferiu a estrutura.

## Checagem

Nenhum critério sem evidência é marcado como aprovado; o risco residual é explícito.

Confira requisitos e versões antes de integrar. Se a evidência faltar, marque a etapa como não executada em vez de presumir que passou. Consulte o [catálogo de fontes](../../catalog/referencias.md).
