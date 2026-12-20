---
name: game-design-loop
description: "Planejar ciclos de gameplay. Use para define core loop, progressão, desafio, telemetria e playtests sem confundir opinião com evidência."
metadata:
  id: KS-0023
  version: "1.0.0"
---

# Planejar ciclos de gameplay

**Área:** Jogos. **ID:** KS-0023.

## Quando usar
Define core loop, progressão, desafio, telemetria e playtests sem confundir opinião com evidência.

## Quando não usar
Uma resposta simples já resolve; a fonte é inacessível; ou não há autorização para executar.

## Entradas
Objetivo, restrições, ambiente, versão, evidência desejada e permissões.

## Procedimento
1. Defina o problema e critérios de sucesso do domínio Jogos.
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

## Fluxo especializado de design de jogos
1. Descreva fantasia do jogador, ações repetidas, feedback, progressão e condição de falha em um diagrama de loop de 30 segundos.
2. Escreva três hipóteses testáveis: clareza do objetivo, variedade de escolhas e equilíbrio de dificuldade.
3. Prototipe a mecânica isolada com arte temporária; não produza assets finais antes de validar diversão.
4. Defina métricas de sessão: duração, taxa de morte, opções usadas, repetição de padrões e desistências.
5. Faça playtest com instruções mínimas; observe comportamento, não apenas opiniões.
6. Ajuste uma variável por rodada; compare antes/depois e registre regressões.

**Exemplo:** habilidade de recarga de 8 s: teste 6/8/10 s, registre frequência de uso e frustração; escolha com base no objetivo do combate, não na média isolada.
