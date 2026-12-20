---
name: publicacao-segura
description: "Prepara uma publicação nova sem expor dados privados, segredos, histórico ou material sem licença. Use quando é hora de publicar código, documentação ou um catálogo público."
metadata:
  id: KS-0003
  version: "1.0.0"
---

# publicacao-segura (KS-0003)

Prepara uma publicação nova sem expor dados privados, segredos, histórico ou material sem licença.

## Quando usar

É hora de publicar código, documentação ou um catálogo público.

## Quando não usar

A tarefa é apenas copiar arquivos entre pastas privadas.

## Pré-requisitos

Escopo de publicação, destino confirmado e uma pasta de preparação separada.

## Roteiro

1. Faça um inventário interno.
2. Use lista explícita de arquivos permitidos.
3. Verifique credenciais, nomes internos, links privados, dados pessoais, anexos e licenças.
4. Publique de árvore limpa, sem histórico privado.
5. Confira URL, visibilidade, árvore e commit após o envio.

## Exemplo guiado

Publique guias genéricos novos e indique documentação pública por link.

**Evite:** Mudar a visibilidade de um repositório privado para reaproveitar um README.

**Se der errado:** Se surgir licença ausente, não copie. Se houver exposição de segredo, revogue-o; remover o arquivo do último commit não basta.

## Como validar

A árvore pública só contém o que foi autorizado e o acesso externo foi confirmado.

## Compatibilidade e fontes

Pode ser lido manualmente em Markdown. Para integração automática, confirme suporte ao formato Agent Skills no cliente. Havendo conflito de instruções, não combine procedimentos incompatíveis nem amplie a autorização.

Veja KR-0003, KR-0005 nas [referências](../../catalog/referencias.md).
