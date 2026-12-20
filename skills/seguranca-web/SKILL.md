---
name: seguranca-web
description: "Revisar segurança web. Use para audita autenticação, validação, autorização e exposição de segredos sem explorar sistemas de terceiros."
metadata:
  id: KS-0028
  version: "1.0.0"
---

# Revisar segurança web

**Área:** Sites. **ID:** KS-0028.

## Quando usar
Audita autenticação, validação, autorização e exposição de segredos sem explorar sistemas de terceiros.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Defina o problema e critérios de sucesso do domínio Sites.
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

## Revisão prática de segurança web
1. Modele ativos, usuários, entradas, fronteiras de confiança e ameaças plausíveis.
2. Verifique autenticação, autorização por recurso, validação no servidor, sessões e proteção contra CSRF quando aplicável.
3. Revise consultas parametrizadas, escaping contextual e política de conteúdo para reduzir injeções e XSS.
4. Inspecione segredos, dependências, cabeçalhos, logs e erros sem vazar dados sensíveis.
5. Faça testes em ambiente autorizado e isolado; não execute varreduras em terceiros sem permissão.
6. Priorize falhas por impacto e explorabilidade; registre correção e teste de regressão.

**Referência:** OWASP Cheat Sheet Series. Nenhuma checklist garante ausência de vulnerabilidades.
