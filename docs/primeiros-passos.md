# Primeiros passos: melhore sua IA com método

Este guia funciona para pessoas que nunca instalaram uma skill. Não pressupõe terminal, Git ou programação.

## Exercício 1 — faça uma pergunta melhor

**Vago:** “Me ensine Python”.

**Mais útil:** “Sou iniciante em Python. Explique listas em português, com um exemplo pequeno. Depois faça três perguntas sem mostrar a resposta. Corrija meus erros e proponha um próximo exercício.”

**Teste:** o resultado inclui explicação, exemplo e perguntas; não revela as respostas antes de você tentar.

## Exercício 2 — faça a IA planejar

Leia [KS-0015](../skills/planejamento-antes-da-execucao/SKILL.md). Peça:

> Quero criar um site simples para apresentar meu portfólio. Antes de escrever código, organize requisitos, etapas, riscos e critérios de aceitação. Não instale nada ainda.

**Teste:** o plano diferencia requisitos de escolhas opcionais, e cada etapa tem resultado verificável.

## Exercício 3 — peça autocrítica baseada em evidências

Leia [KS-0014](../skills/autoavaliacao-criteriosa/SKILL.md). Peça:

> Revise sua resposta por precisão, clareza, completude, segurança e aderência ao objetivo. Mostre falhas concretas, corrija-as e não afirme testes que não executou.

**Teste:** a IA aponta problemas específicos e mostra a versão corrigida. Uma nota sem evidências não comprova qualidade.

## Exercício 4 — escolha a skill certa

Leia [KS-0022](../skills/roteador-de-skills/SKILL.md). Peça:

> Meu problema é [descrição]. Leia o índice do Kalius Knowledge Hub, selecione a skill mais adequada e explique por que não escolheu outras. Se não precisar de skill, diga isso.

**Teste:** ela escolhe por objetivo e restrições, sem carregar toda a biblioteca.

## Exercício 5 — avalie uma integração

Leia [KS-0037](../skills/descoberta-de-recursos-para-projetos/SKILL.md) e [KS-0039](../skills/selecao-segura-de-mcps-e-plugins/SKILL.md). Peça:

> Preciso testar uma interface web. Compare ferramentas que já tenho com Playwright MCP. Explique permissões, requisitos, custo, riscos e teste mínimo. Não instale sem autorização.

**Teste:** a IA considera a alternativa de não instalar nada.

## Para agentes

1. Leia [AGENTS.md](../AGENTS.md) e [catalog/index.json](../catalog/index.json).
2. Escolha uma skill principal e no máximo uma complementar.
3. Leia o SKILL.md completo das selecionadas.
4. Defina critério de aceitação, execute apenas o autorizado e registre evidências.
5. Separe **encontrado**, **lido**, **testado** e **executado**.

## Erros comuns

- Confundir skills com treinamento de modelo.
- Colar prompts gigantes sem necessidade.
- Instalar tudo de uma vez.
- Dar acesso a contas e arquivos antes de entender permissões.
- Tratar um README como prova de funcionamento.
- Confundir nota 10 com teste concluído.

**Próxima leitura:** [navegação por áreas](../catalog/areas.md) ou [ferramentas](../ferramentas/README.md).
