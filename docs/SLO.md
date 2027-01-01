# Slo - Versao Fixada MCP

Conferencia de lancamento MCP com versao exata, registro de aprovada com publicador e sessao governada. Caso de 10/12/2026, frescor ate 2027-06-10. Uso no README, ameacas em THREAT-MODEL.md.

## Ensaio de recuperação de desastre (DiRT), 2027-01-01

ESP-10 da A204, aplicada porque há serviço em operação na máquina de
quem usa: servidor MCP e borda HTTP governada, cuja queda ou resposta
errada pode liberar lançamento sem pin. Ensaio periódico planejado,
trimestral e a cada mudança no conferidor: matar ficticiamente o
processo no meio de uma conferência e provar que o cliente recebe
recusa, nunca permissão por ausência de resposta; derrubar a borda
HTTP e conferir que loopback segue e fora de loopback continua
exigindo token; corromper cópia do registro de aprovadas em ambiente
descartável e provar que troca de publicador bloqueia na volta.

Regras de engajamento: incidente real de lançamento suspeito aborta o
ensaio e prevalece; parada imediata se qualquer caso sem pin passar
durante o ensaio. Papéis nomeados antes: comando declara início, fim
e aborto, comunicação registra no runbook, observação compara o
comportamento com o esperado e caça ponto único de falha, como
depender só do registro local. Achado vira correção com dono e prazo
e novo ensaio prova; resultado datado fica neste arquivo.
