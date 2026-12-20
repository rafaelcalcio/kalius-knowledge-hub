---
name: roteador-de-skills
description: "Selecionar a skill certa. Use para roteia tarefas para skills usando intenção, contexto, risco, disponibilidade e testes; decide quando não usar nenhuma."
metadata:
  id: KS-0022
  version: "1.0.0"
---

# Selecionar a skill certa

**Área:** Orquestração. **ID:** KS-0022.

## Quando usar
Roteia tarefas para skills usando intenção, contexto, risco, disponibilidade e testes; decide quando não usar nenhuma.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Leia somente os metadados do catálogo; não carregue todas as skills.
2. Extraia intenção, domínio, risco, formato de saída, ambiente e permissões.
3. Filtre por `when`, `avoid`, requisitos, disponibilidade e compatibilidade.
4. Classifique candidatas: aderência ao objetivo (0–4), adequação ao ambiente (0–2), evidência e manutenção (0–2), custo e risco (0–2). Registre justificativa, não simule precisão.
5. Se nenhuma candidata superar uma solução direta, não use skill. Em empate, escolha a mais específica e com menor risco.
6. Selecione uma principal e no máximo uma complementar; leia os SKILL.md completos apenas agora.
7. Resolva conflitos por instruções superiores, permissões e contexto; nunca execute código externo automaticamente.
8. Planeje, execute apenas o autorizado, valide com evidências e registre falhas de roteamento.
9. Reavalie a escolha quando objetivo, ambiente ou evidência mudarem.

## Exercício
Use um caso fictício; descreva a entrada, uma falha provável, a correção e como verificar.

## Critérios de qualidade
- Resultado atende ao objetivo e restrições.
- Afirmações críticas têm fonte ou são marcadas como hipótese.
- Testes realizados são separados dos apenas propostos.
- Não houve instalação, publicação ou alteração sem autorização.
- Falhas são registradas com causa e correção.

## Fontes e limites
Consulte `catalog/index.json` e `catalog/repositorios.md`; valide versões e licenças no site oficial. O guia é original e não incorpora código externo. Em temas jurídicos, não substitui aconselhamento profissional individualizado.
