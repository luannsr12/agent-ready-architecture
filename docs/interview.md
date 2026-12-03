# Roteiro de demonstração — Dev Experience (3 minutos)

1. Problema (30s): geração de código rápida não garante entrega rápida. Alterações não solicitadas e regressões geram investigação, rollback e custo. O problema não desaparece trocando o modelo ou executando localmente.
2. Arquitetura (45s): mostre o primeiro diagrama. Cada módulo tem contrato funcional, regras de interface, instruções agnósticas ao modelo, allowlist e testes que o implementador não pode redefinir. A aplicação compõe os módulos por interfaces explícitas.
3. Demonstração (60s): abra `modules/cart/agent/contract.md`, `scope.json` e `tests/contract.test.cjs`. Rode `python3 scripts/demo.py`. Mostre a refatoração válida, a regressão funcional e visual detectadas e a tentativa de editar os testes bloqueada.
4. Dev Experience (30s): investimento inicial amortizado, contexto reutilizável, feedback rápido, mudança de fornecedor sem perder regras do projeto. A medida é tempo até uma entrega confiável, não tempo até o primeiro diff.
5. Honestidade técnica (15s): o gate local e os testes foram executados; a integração Docker/GitHub e a renderização Expo ainda exigem validação. O desenho é um protótipo demonstrativo, não um sandbox adversarial completo.
