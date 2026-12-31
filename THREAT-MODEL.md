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
