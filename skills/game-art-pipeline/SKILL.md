---
name: game-art-pipeline
description: "Organizar arte e animação de jogos. Use para cria direção visual, sprites, retratos, animações, exportação e critérios de consistência."
metadata:
  id: KS-0024
  version: "1.0.0"
---

# Organizar arte e animação de jogos

**Área:** Jogos. **ID:** KS-0024.

## Quando usar
Cria direção visual, sprites, retratos, animações, exportação e critérios de consistência.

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

## Pipeline especializado de arte para jogos
1. Fixe resolução-base, grade de pixels, escala de exibição, paleta, iluminação e espessura de contornos.
2. Faça folha-modelo com silhueta, vista de jogo e retrato do mesmo personagem; defina invariantes visuais.
3. Produza sprite neutro, animações-chave e transições; compare volume, acessórios e direção da luz frame a frame.
4. Teste legibilidade no tamanho real e com fundo claro/escuro; evite suavização que destrói pixel art.
5. Integre no motor em cena de teste, com filtros, importação, pivô e hitbox verificados.
6. Revise consistência entre idle, movimento, ataque, dano e retrato; mantenha checklist e exemplos aprovados.

**Aceitação:** personagem reconhecível sem ampliar imagem, sem pixels mistos e sem mudança arbitrária de proporção entre estados.
