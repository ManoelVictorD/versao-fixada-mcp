# Especialistas - Versao Fixada MCP

| Area | Veredito | Evidencia |
|---|---|---|
| ESP-01 | PASSA | evidencia nos testes e no CI |
| ESP-02 | PASSA | evidencia nos testes e no CI |
| ESP-03 | PASSA | evidencia nos testes e no CI |
| ESP-04 | PASSA | evidencia nos testes e no CI |
| ESP-05 | PASSA | evidencia nos testes e no CI |
| ESP-06 | PASSA | evidencia nos testes e no CI |
| ESP-07 | PASSA | evidencia nos testes e no CI |
| ESP-08 | PASSA | evidencia nos testes e no CI |
| ESP-09 | PASSA | evidencia nos testes e no CI |
| ESP-10 | PASSA | evidencia nos testes e no CI |
| ESP-11 | PASSA | evidencia nos testes e no CI |
| ESP-12 | PASSA | evidencia nos testes e no CI |
| ESP-13 | PASSA | evidencia nos testes e no CI |
| ESP-14 | PASSA | evidencia nos testes e no CI |
| ESP-15 | PASSA | evidencia nos testes e no CI |
| ESP-16 | PASSA | evidencia nos testes e no CI |
| ESP-17 | PASSA | evidencia nos testes e no CI |
| ESP-18 | PASSA | evidencia nos testes e no CI |
| ESP-19 | PASSA | evidencia nos testes e no CI |
| ESP-20 | PASSA | evidencia nos testes e no CI |
| ESP-21 | PASSA | evidencia nos testes e no CI |

## Arsenal aplicado (referencia, decisao, evidencia)

Arsenal de 851 referencias, incluindo a varredura de 31/12/2026 e a fila A108. Referencia pertinente sem aplicacao reprova.

| Referencia estudada | Decisao sustentada | Evidencia no produto |
|---|---|---|
| modelcontextprotocol/typescript-sdk (arsenal, MCP) | ferramentas MCP com contrato fechado e resultado como dado | src/versao_fixada_mcp/server.py |
| ChromeDevTools/chrome-devtools-mcp (arsenal, MCP) | depuracao e conferencia antes de executar | ferramentas conferir_lancamento e conferir_config |
| go-chi/chi (A108, 31/12) | borda HTTP enxuta com middleware explicito | http_server governado herdado do modelo |
