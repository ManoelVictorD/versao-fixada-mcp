# Modelo de ameacas - Versao Fixada MCP

## Superficie

Servidor MCP stdio e Streamable HTTP governado. O comando conferido e dado, nunca executado por esta ferramenta.

| Ameaca | Prevencao | Deteccao | Teste |
|---|---|---|---|
| Lancamento sem pin puxa malware | Versao exata obrigatoria, bloqueio sem pin | Ferramenta de conferencia | tests/test_pin.py |
| Troca de publicador | Registro de versao aprovada com publicador | Conferencia antes do lancamento | tests/test_pin.py |
| Sessao sem limite | Teto global e por cliente, expiracao, 429 com Retry-After | Metrica de sessao | testes do governador |
| DNS rebinding e Origin aberta | Host conferido, Origin em lista fechada, token fora de loopback | Testes HTTP adversariais | tests do modelo |
| Copia nao autorizada | Canary token A49 plantado, nunca acessado | Alerta do canario | workflow canary-trava |

- **Canary token (A49) plantado em 31/12/2026:** URL - https://ebm1vqcogttq4kzzl5zdg667g.canarytokens.com/stuff/about/ebm1vqcogttq4kzzl5zdg667g/payments.jsstuff/about/ebm1vqcogttq4kzzl5zdg667g/payments.js

## Catálogo de ameaças A57 a A64 e matriz de testes A65 (correção 2026-12-31)

Matriz viva deste produto (conferência de lançamento MCP com versão exata, hash e publicador fixados), revisada na correção da
auditoria de 2026-12-31. Ameaça central: lançamento trocado sem pin e troca silenciosa de publicador. Dados em jogo:
configuração de servidores MCP com versão, hash e publicador declarados.

| Item | Leitura neste repo | Prevenção e detecção com evidência |
|---|---|---|
| A57 catálogo autoritativo | OWASP Top 10 e API Security lidos contra src/versao_fixada_mcp/pin.py | entrada validada no núcleo, teste em tests/test_pin.py, SAST e varredura de segredos no CI |
| A58 ASVS por risco | nível proporcional ao dado tratado, sem login nem pagamento | validação, CSP e cabeçalhos conferidos no gate; achado mapeado para CWE no registro |
| A59 LLM, agente e MCP | conteúdo externo é entrada não confiável neste produto | nenhuma instrução vinda de dado colado é executada; recusa registrada sem segredo |
| A60 KEV e inventário | dependências inventariadas em lockfile e SBOM | Dependabot, auditoria de dependências e SBOM no CI; match exige correção na mesma passada |
| A61 SLSA e proveniência | release com atestação quando houver corte público | workflow de release com SBOM; sem corte, fica registrado como não aplicável por ausência de release |
| A62 superfícies | superfície real declarada no desenho do produto | trilha própria só onde a superfície existe; ausência nomeada, nunca por improbabilidade |
| A63 humano | golpe social é parte da dor que o produto treina ou expõe | orientação de conferência por canal conhecido dentro da própria interface |
| A64 detecção e resposta | plano em INCIDENT-RESPONSE.md e drill de rollback | exercício datado no repositório, log sem dado pessoal, MTTR registrado quando houver incidente |

Matriz de testes A65: unidade e componente em tests/test_pin.py, integração
ponta a ponta do fluxo principal, contrato de entrada e saída do núcleo,
E2E e UI nos três tamanhos, acessibilidade com axe, regressão visual com
baseline, performance com orçamento medido, SAST, DAST, SCA, segredos,
fuzz e mutação dirigida. Camada sem superfície neste produto entra como
não aplicável nomeada na matriz, com o motivo escrito, e camada com
superfície sem teste reprova na auditoria recorrente.
