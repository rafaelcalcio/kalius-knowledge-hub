# Plugins e conectores: escolha e operação

**Escopo:** catálogo de categorias de integração. Disponibilidade, instalação, autenticação e permissões variam por produto, plano, região e versão. Nenhuma integração é instalada por este documento.

| Plugin ou conector | Quando usar | Como operar com segurança | Quando evitar |
|---|---|---|---|
| GitHub | Consultar código, issues, PRs, commits e CI | Conectar conta autorizada; começar por leitura; limitar repositórios e escopos; confirmar antes de escrever | Sem autorização para o repositório ou com token amplo desnecessário |
| Google Drive/Docs/Sheets | Ler, organizar e editar documentos e planilhas | Localizar arquivo correto, conferir permissões, pré-visualizar mudanças e verificar revisão | Quando os dados não precisam sair do ambiente atual |
| Notion | Conhecimento, especificações, projetos e tarefas | Pesquisar páginas existentes; evitar duplicatas; preservar fontes e links | Quando não há workspace autorizado |
| Figma | Design de interfaces e sistemas visuais | Ler arquivos e componentes, manter tokens e validar mudanças no arquivo certo | Quando uma descrição textual já resolve |
| Airtable | Registros operacionais e fluxos estruturados | Inspecionar esquema, filtrar registros e testar atualização em registro fictício | Quando não há necessidade de banco colaborativo |
| Dropbox | Buscar e inspecionar arquivos | Confirmar caminho, proprietário e permissões; preferir leitura | Quando um arquivo já está disponível no contexto |
| Saúde/Health | Informações pessoais de saúde | Usar apenas em tarefa de saúde autorizada; limitar dados compartilhados | Fora de contexto de saúde ou sem elegibilidade |
| Data Analytics | Relatórios e análises de métricas | Validar fontes, granularidade, cálculos e interpretações | Quando não há dados confiáveis |

## Procedimento por plugin
1. Defina a operação: buscar, ler, criar, editar ou compartilhar.
2. Confira se o plugin está disponível e conectado no ambiente real; **não presuma** instalação.
3. Leia a documentação do fornecedor e as permissões exigidas; prefira leitura.
4. Consulte skills específicas da integração e valide compatibilidade com o host.
5. Faça uma operação de teste autorizada; guarde referência e resultado.
6. Para escrita, confirme alvo, escopo e impacto; valide resultado depois.
7. Documente revogação de acesso e política de retenção de dados.

## Prompt para IA
> Tenho a tarefa [objetivo] no aplicativo [nome]. Verifique se há plugin conectado, explique ferramentas disponíveis e permissões, escolha a operação de menor risco, peça autorização para alterações sensíveis, execute somente o permitido e confira o resultado. Não invente integração nem estado de conexão.

**Aviso:** este diretório descreve classes de plugins, não recomenda instalar todos nem confirma suporte em qualquer conta.
