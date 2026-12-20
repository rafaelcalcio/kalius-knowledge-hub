---
name: analise-de-repositorios
description: "Auditar repositórios antes de recomendar. Use para verifica autoria, licença, atividade, issues, releases, scripts e permissões."
metadata:
  id: KS-0034
  version: "1.0.0"
---

# Auditar repositórios antes de recomendar

**Área:** Curadoria. **ID:** KS-0034.

## Quando usar
Verifica autoria, licença, atividade, issues, releases, scripts e permissões.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Defina o problema e critérios de sucesso do domínio Curadoria.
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
1. Confirme mantenedor, URL canônica, licença e release.
2. Inspecione README, manifestos, scripts, hooks, CI e dependências.
3. Examine issues, commits e relatos de segurança recentes.
4. Avalie telemetria, rede, segredos, permissões e cadeia de suprimentos.
5. Reproduza exemplo mínimo em isolamento, com dados fictícios.
6. Registre estado encontrado/analisado/testado/aprovado, evidências e alternativas.

**Aceitação:** nenhuma integração obtém acesso real antes de revisão e autorização.
