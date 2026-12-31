# Versao Fixada MCP

Servidor e cliente MCP de conferencia de lancamento: le a configuracao, exige versao exata e hash quando houver, recusa lancamento sem pin ou com troca de publicador e registra a versao aprovada por servidor.

**Demo:** https://manoelvictord.github.io/versao-fixada-mcp/
**Repositorio:** https://github.com/ManoelVictorD/versao-fixada-mcp

## A dor

Em 10/12/2026 a versao 0.18.1 do zotero-mcp-server saiu no PyPI com conta de mantenedor roubada e clientes MCP sem versao fixada puxaram a versao maliciosa sozinhos na inicializacao, antes mesmo de o agente listar ferramentas.

## Ferramentas

- `conferir_lancamento`: comando entra, veredito de pin sai.
- `conferir_config`: configuracao inteira de servidores em JSON.
- `registrar_versao_aprovada` e `conferir_versao_aprovada`: versao e publicador aprovados por servidor, troca bloqueia.
- Sessao governada herdada do modelo: teto, expiracao, metrica e auditoria sem identificador em claro.

## Uso

```bash
pip install -e .
versao-fixada-mcp --help
```

Transporte stdio local e Streamable HTTP governado, com token obrigatorio fora de loopback, Origin em lista fechada e Host conferido contra DNS rebinding.

## Fontes e datas

- Caso zotero-mcp-server 0.18.1 em 10/12/2026, conta de mantenedor roubada, cliente sem pin atualizou sozinho.
- Frescor da base do caso valido ate 2027-06-10, com gate que falha ao vencer.

## Seguranca

- **Canary token (A49) plantado em 31/12/2026:** URL - https://ebm1vqcogttq4kzzl5zdg667g.canarytokens.com/stuff/about/ebm1vqcogttq4kzzl5zdg667g/payments.jsstuff/about/ebm1vqcogttq4kzzl5zdg667g/payments.js
- Detalhes em [THREAT-MODEL.md](THREAT-MODEL.md).

## Licenca

MIT.
