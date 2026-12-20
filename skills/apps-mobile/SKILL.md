---
name: apps-mobile
description: "Planejar e testar aplicativos. Use para define plataformas, fluxos, estados offline, privacidade, acessibilidade e testes."
metadata:
  id: KS-0029
  version: "1.0.0"
---

# Planejar e testar aplicativos

**Área:** Aplicativos. **ID:** KS-0029.

## Quando usar
Define plataformas, fluxos, estados offline, privacidade, acessibilidade e testes.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Defina o problema e critérios de sucesso do domínio Aplicativos.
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

## Pipeline de aplicativos móveis
1. Defina plataforma, versão mínima, requisitos offline, acessibilidade e permissões estritamente necessárias.
2. Separe UI, estado, domínio e persistência; planeje navegação e estados vazios/erro.
3. Valide comportamento em perda de rede, retomada, rotação, memória limitada e notificações.
4. Trate tokens e dados pessoais com armazenamento apropriado e política de exclusão.
5. Teste em emulador e dispositivo físico representativo; registre versões e diferenças.
6. Prepare builds reproduzíveis, assinaturas, revisão de permissões e checklist de publicação.

**Aceitação:** fluxos principais funcionam com rede instável e mensagens de erro úteis.
