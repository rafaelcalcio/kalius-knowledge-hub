---
name: revisao-de-arquitetura
description: "Revisar arquitetura de software. Use para analisa limites de módulos, acoplamento, trade-offs, migração e testes."
metadata:
  id: KS-0035
  version: "1.0.0"
---

# Revisar arquitetura de software

**Área:** Engenharia. **ID:** KS-0035.

## Quando usar
Analisa limites de módulos, acoplamento, trade-offs, migração e testes.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Defina o problema e critérios de sucesso do domínio Engenharia.
2. Recupere requisitos, restrições, fontes primárias e versões atuais.
3. Identifique riscos, dependências e opções alternativas.
4. Planeje uma entrega mínima reversível e o teste de aceitação.
5. Execute somente etapas autorizadas; registre decisões e resultados.
6. Revise qualidade, acessibilidade, segurança, custo e consistência conforme o domínio.
7. Separe observação, hipótese e pendência; não declare validação sem executar o teste.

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

## Procedimento especializado
1. Identifique objetivos: desempenho, disponibilidade, custo, segurança e evolução.
2. Mapeie módulos, dependências, dados e pontos de falha.
3. Registre decisões e trade-offs em ADRs curtos.
4. Avalie acoplamento, coesão, contratos e observabilidade.
5. Prefira mudanças incrementais com testes e rollback, não reescrita sem evidência.
6. Meça impacto e registre dívida técnica residual.

**Exemplo:** separar persistência da UI quando testes forem prejudicados, sem abstrações supérfluas.
