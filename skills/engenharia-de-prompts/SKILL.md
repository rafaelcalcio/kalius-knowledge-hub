---
name: engenharia-de-prompts
description: "Escrever, revisar e testar prompts para perguntas, ordens, pesquisa, criação e agentes. Use quando quando instruções vagas geram ambiguidade, erros ou saídas inconsistentes."
metadata:
  id: KS-0038
  version: "1.0.0"
---

# Engenharia de prompts para perguntas, ordens e agentes

## Quando usar
Quando for necessário formular perguntas precisas, instruções executáveis, pesquisas, revisões, tarefas criativas ou comandos para agentes.

## Método COTEVA
1. **Contexto**: forneça apenas fatos necessários, ambiente, versões e fontes. Separe fatos de suposições.
2. **Objetivo**: declare o resultado desejado com verbo concreto. Para perguntas, indique o nível de profundidade; para ordens, a ação permitida.
3. **Tarefa e limites**: detalhe escopo, não-objetivos, restrições, orçamento, segurança, privacidade e necessidade de confirmação.
4. **Evidência**: especifique fontes, critérios de qualidade, testes e como tratar dados ausentes.
5. **Visualização/saída**: defina formato, idioma, extensão, público e exemplos quando ajudarem.
6. **Avaliação**: exija checagem de consistência, correção de falhas e relatório do que foi realmente executado.

## Modelos
### Pergunta
`Explique [assunto] para [público], considerando [contexto]. Compare [alternativas], use [fontes] e diferencie fatos de hipóteses. Responda em [formato].`

### Ordem de execução
`Objetivo: [resultado]. Contexto: [ambiente]. Pode alterar: [escopo]. Não pode alterar: [limites]. Planeje dependências e riscos; execute etapas reversíveis; rode [testes]. Entregue mudanças, evidências, falhas e pendências. Não declare sucesso sem confirmação.`

### Pesquisa
`Pesquise [tema] em [fontes oficiais e comunitárias], com recorte de [data/versão]. Compare [critérios], cite links, descarte fontes desatualizadas e apresente nível de confiança.`

### Criação
`Crie [artefato] para [público], com [estilo], [requisitos], [restrições] e [exemplos]. Verifique consistência, originalidade e adequação antes de entregar.`

### Agente/orquestrador
`Decomponha [objetivo] em tarefas independentes. Atribua entradas, saídas, permissões e testes por tarefa. Evite escrita concorrente. Integre, revise e informe resultados observados.`

## Como avaliar um prompt
Teste com três entradas (normal, ambígua, adversarial); verifique aderência, precisão, segurança, completude, custo e reprodutibilidade. Compare prompt curto com versão estruturada. Não use verbosidade como substituto de clareza; não peça raciocínio privado ou garantia impossível.

## Erros comuns
Objetivo sem contexto; formato não definido; instruções contraditórias; permissão implícita; exigir certeza absoluta; misturar dados não confiáveis com ordens; mandar instalar tudo.

## Segurança e compatibilidade
Respeite instruções superiores, limites de acesso e consentimento. Consulte fontes oficiais e o índice JSON. Guia documental; não implica instalação ou testes.
