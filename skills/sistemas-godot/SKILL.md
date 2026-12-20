---
name: sistemas-godot
description: "Separe cenas, nós, dados, sinais e integração com ferramentas para reduzir acoplamento."
metadata:
  id: KS-0010
  version: "1.0.0"
---

# sistemas-godot (KS-0010)

Separe cenas, nós, dados, sinais e integração com ferramentas para reduzir acoplamento.

## Quando usar e quando não usar

Use quando o resultado puder ser comparado com um critério objetivo. Evite se a tarefa for trivial, estiver fora do escopo, ou se depender de acesso ainda não confirmado.

## Pré-requisitos e procedimento

Defina o ambiente, o objetivo observável e a fonte de referência. Verifique permissões antes de alterações ou instalação.

Não coloque estado de partida em recursos compartilhados sem testar. Teste duas instâncias isoladas; valide versão/permissões antes de ativar um plugin; não automatize edição fora do escopo.

## Exercício

Use sinais para propagar dano ao HUD e recursos para configuração; emita o sinal em teste antes de executar uma cena completa.

## Checagem

O jogo funciona com cenas instanciadas duas vezes e o teste comprova que o estado de uma não vaza para a outra.

Confira requisitos e versões antes de integrar. Se a evidência faltar, marque a etapa como não executada em vez de presumir que passou. Consulte o [catálogo de fontes](../../catalog/referencias.md).
