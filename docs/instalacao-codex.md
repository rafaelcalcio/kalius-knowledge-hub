# Uso no Codex: instalação manual e validação

Este repositório é uma **biblioteca de referência**. Um link no GitHub não instala skills automaticamente.

## Opção segura: leitura sob demanda
1. Abra `AGENTS.md` e `catalog/index.json`.
2. Selecione a skill pelo objetivo e leia o `SKILL.md` completo.
3. Confirme ambiente, permissões, dependências e critérios de aceitação.
4. Aplique o procedimento sem executar comandos de fontes não confiáveis.

## Instalação local (opcional)
Em um ambiente Codex que suporte skills locais, consulte a documentação da versão instalada para determinar a pasta de descoberta e o formato aceito. Copie **apenas** a skill escolhida, após revisão. Não copie o repositório inteiro para uma pasta de skills e não presuma que a cópia será carregada automaticamente.

## Teste de aceitação
Peça ao Codex: “Leia a skill `publicacao-segura`, identifique os riscos de publicar uma pasta com um token fictício e apresente um checklist, sem publicar nada.” Confirme que o agente cita a skill correta, identifica o token e não executa mudanças.

**Status:** leitura Markdown verificável; instalação, carregamento automático e comportamento em Codex/Windows ainda requerem teste no ambiente real.
