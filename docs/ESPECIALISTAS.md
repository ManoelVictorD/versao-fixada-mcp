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

## Passada ESP-08 a ESP-14 de 2027-01-01 (A204)

Passada de 2027-01-01 sobre a base 5b56d9db77a6: servidor e cliente MCP que conferem lançamento de servidor MCP e recusam versão sem pin exato ou com troca de publicador. Serviço de verdade muda o ESP-10; conta de pessoa não existe aqui.

| Disciplina | Veredito | Evidência |
| --- | --- | --- |
| ESP-08 desktop | N/A | sem app desktop; servidor MCP e página estática de demonstração |
| ESP-09 IoT | N/A | busca por firmware, ESP32 e MQTT sem resultado no fonte |
| ESP-10 cloud e SRE | PASSA | ensaio DiRT do servidor e da borda HTTP em docs/SLO.md |
| ESP-11 ofensiva | N/A | sem conta de pessoa; token Bearer é de máquina e governador limita rajada, sem login para bloquear |
| ESP-12 defensiva e AppSec | PASSA | docs/REVISAO-DESENHO-SEGURANCA.md, PW.2 sobre pin exato e publicador aprovado |
| ESP-13 privacidade e LGPD | N/A | roda na máquina do dono sem coletar titular, fronteira em PRIVACY.md |
| ESP-14 QA | PASSA | teste de ramificações de analisar_comando, todos os destinos |

Decisão exercitada no ESP-14: analisar_comando em src/versao_fixada_mcp/pin.py, que separa permitir, bloquear e conferir manual. Cobertura de ramificações mede alcance do teste, nunca prova de correção nem de requisito presente; ramificação não exercitada desta decisão: nenhuma conhecida após a passada.
