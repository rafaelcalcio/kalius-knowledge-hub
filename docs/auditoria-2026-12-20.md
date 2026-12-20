# Auditoria documental — 2026-12-20

## Escopo e evidências
Foram lidos diretamente no GitHub README, AGENTS, CONTRIBUTING, CHANGELOG, catálogo, referências, documentos e seis skills. A presença do índice JSON foi confirmada; não equivale a executar todas as skills.

## Achados
- **Risco alto:** repositório público exige verificação de segredos, licenças e histórico. Nenhuma auditoria retrospectiva integral do histórico foi concluída.
- **Risco médio:** não havia validador automatizado do índice nem CI verificável. Adicionados `scripts/validate_catalog.py` e workflow.
- **Risco médio:** instruções de instalação do Codex não estavam explícitas. Adicionado guia que distingue leitura de instalação real.
- **Risco médio:** CHANGELOG registra 13 skills, mas README destaca apenas seis; o catálogo completo permanece fonte canônica.
- **Limitação:** sem acesso ao computador do usuário, não é possível confirmar carregamento das skills no Codex, execução Godot ou sincronização Obsidian.

## Critérios de conclusão
1. Executar `python scripts/validate_catalog.py` e obter zero erros.
2. Confirmar workflow verde no GitHub Actions.
3. Revisar manualmente histórico público, permissões, licenças e links.
4. Testar a skill escolhida no Codex real, com dados fictícios.
5. Registrar resultados observados e pendências, sem declarar etapas não executadas.

Este documento distingue revisão documental de teste de integração.
