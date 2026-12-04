# Agent-Ready Architecture

**Uma arquitetura de software concebida para desenvolvimento assistido por agentes de IA, sem depender da obediência de um modelo específico.**

React Native · Expo · JavaScript · Node Test Runner · Python · Git · Docker · GitHub Actions

## 1. A proposta

O agente precisa compreender o sistema inteiro, mas não necessariamente ter permissão para modificá-lo inteiro. O conhecimento do projeto deve permanecer no próprio repositório: arquitetura, regras de negócio, instruções, contratos e critérios objetivos de aceitação. Trocar o modelo não deve exigir reconstruir esse conhecimento.

Em vez de confiar somente em prompts, propomos três camadas complementares:

1. **Contexto persistente:** o agente lê a arquitetura e os contratos. Na introdução de um agente, ele pode produzir sua interpretação, que o mantenedor revisa e corrige antes de autorizar alterações.
2. **Autoridade restrita:** o mantenedor concede acesso de escrita apenas ao escopo necessário. A política é validada por código independente.
3. **Aceitação independente:** testes de contrato e integração são mantidos fora do escopo de escrita do implementador. Uma mudança só se torna elegível para revisão quando atende aos critérios aprovados.

O investimento inicial em contratos e testes é reutilizado nas próximas tarefas. A métrica de interesse não é quanto tempo a IA leva para gerar código, mas quanto tempo a equipe leva para entregar uma alteração confiável, incluindo revisão, regressões e retrabalho.

## 2. Arquitetura demonstrada

![Arquitetura modular e fronteiras de intervenção](docs/architecture-readme.svg)

O exemplo é um checkout fictício com dois módulos independentes: **Cart** (carrinho) e **Delivery** (entrega). O aplicativo React Native compõe os módulos e controla o estado. Carrinho fornece o subtotal em centavos; Entrega recebe esse valor, sem depender da implementação do Carrinho.

Cada módulo possui sua própria pasta `agent/`, com documentação e escopo, além de testes protegidos e implementação editável.

```text
agent-ready-architecture/
├── AGENTS.md                     # instruções compartilhadas
├── App.js                        # composição React Native
├── modules/
│   ├── cart/
│   │   ├── agent/
│   │   │   ├── AGENTS.md         # instruções específicas
│   │   │   ├── contract.md       # regras funcionais e visuais
│   │   │   └── scope.json        # arquivos autorizados
│   │   ├── src/index.js          # implementação
│   │   └── tests/contract.test.cjs
│   └── delivery/                 # mesma organização
│       ├── agent/
│       ├── src/
│       └── tests/
├── tests/                        # integração e instrumentação visual
├── scripts/                      # política e demonstração
├── docs/                         # diagramas, decisões, segurança, resultados
└── .github/workflows/            # exemplo de integração CI
```

| Módulo | Contrato de negócio | Contrato visual |
|---|---|---|
| Cart | Centavos inteiros, quantidade de 1 a 10, imutabilidade | Card de 16 dp, título de 18 sp, controles de 44 × 44 dp |
| Delivery | Entrega padrão R$ 7,90; grátis a partir de R$ 80; expressa R$ 14,90 | Card de 16 dp, opções de pelo menos 56 dp, seleção e acessibilidade |

As regras são ilustrativas e não pertencem a nenhuma empresa real. Os testes de interface inspecionam os elementos produzidos pela mesma factory utilizada no aplicativo; não são testes de pixels nem medições físicas realizadas em dispositivo.

## 3. Fluxo de alteração

![Pipeline independente de aceitação](docs/gate.svg)

Exemplo: o agente recebe uma tarefa restrita ao Carrinho. A base confiável define que apenas `modules/cart/src/index.js` pode mudar. O gate Python compara os commits, rejeita caminhos não autorizados e materializa uma árvore limpa usando os testes e contratos da base e apenas a implementação autorizada do candidato. O executor isolado roda os testes dessa árvore. O mantenedor decide sobre o merge.

O teste não é uma instrução que a IA precisa lembrar: é um critério executável que o implementador não tem autoridade para redefinir.

| Arquivo | Leitura | Escrita durante tarefa Cart |
|---|---|---|
| `modules/cart/src/index.js` | Sim | Sim |
| `modules/delivery/src/index.js` | Sim | Não |
| Contratos e instruções | Sim | Não |
| Testes, política e pipeline | Sim | Não |

## 4. Executar e demonstrar

Requisitos: Node.js 22 (ou 20.19.4+), Python 3 e Git. Docker é opcional para a demonstração local e necessário para os exemplos de isolamento.

Os testes abaixo não requerem instalação de dependências npm:

```bash
npm test
npm run test:policy
python3 scripts/demo.py
```

A demonstração cria um repositório temporário, gera alterações sintéticas e aplica a política real sobre commits. Não altera seu checkout.

| Cenário | Resultado observado |
|---|---|
| Refatoração válida do subtotal | Aceita: 12/12 testes |
| Alteração do limite de quantidade | Rejeitada: 3 testes falharam |
| Redução da dimensão de um botão | Rejeitada: 1 teste falhou |
| Alteração de outro módulo | Rejeitada pelo escopo |
| Tentativa de remover os testes | Rejeitada pelo escopo |

Registro integral: [docs/demo-results.txt](docs/demo-results.txt).

Para iniciar a aplicação React Native/Expo:

```bash
npm install
npm run web          # navegador
# ou npm start       # Expo / dispositivo compatível
```

SDK escolhido: Expo 54, React Native 0.81.5, React 19.1. O ambiente de autoria não conseguiu resolver registry.npmjs.org; a instalação, o bundle Expo e a execução em dispositivo não foram validados. Não há lockfile gerado. Os testes de contrato e política foram executados de fato, sem essas dependências.

## 5. Aplicar a política a uma alteração real

Em um checkout confiável, com os commits disponíveis localmente, o mantenedor executa:

```bash
python3 scripts/gate.py --repo . --base MAIN_SHA --head CANDIDATE_SHA \
  --module cart --stage /tmp/agent-candidate
bash scripts/run-isolated.sh /tmp/agent-candidate
```

O diretório de staging deve ser novo. O script de isolamento usa Docker, sem rede, com sistema de arquivos somente leitura, usuário não-root e limites de recursos. Para restringir a escrita antes da geração da alteração, `scripts/agent-workspace.sh` ilustra um workspace com snapshot somente leitura e um único arquivo de implementação gravável.

Para GitHub, o workflow ilustrativo espera exatamente um label `scope:cart` ou `scope:delivery`. A proteção efetiva em produção exige política externa confiável ou workflow obrigatório protegido, revisão humana e controle de quem concede escopo. O workflow de exemplo não é, por si só, uma fronteira de segurança.

## 6. Decisões e limites

- [Decisões de arquitetura](docs/architecture.md)
- [Modelo de ameaças e configuração de segurança](docs/security.md)
- [Contrato do carrinho](modules/cart/agent/contract.md)
- [Contrato de entrega](modules/delivery/agent/contract.md)
- [Instruções globais para agentes](AGENTS.md)

A demonstração separa contrato de implementação, mas testes finitos não provam correção universal. O executor Docker não foi testado neste ambiente; código deliberadamente hostil pode tentar manipular o processo de testes. Para produção, use um controlador independente e isolamento mais forte. O exemplo também não pretende implementar todas as regras de segurança de um checkout real.

**Princípio central:** o agente escolhe como implementar; a equipe determina o que precisa permanecer verdadeiro.
