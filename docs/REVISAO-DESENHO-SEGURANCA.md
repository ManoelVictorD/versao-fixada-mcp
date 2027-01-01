# Revisão de desenho contra requisitos de segurança, Versão Fixada MCP

Registro PW.2 (SSDF 1.1, A204, ESP-12) de 2027-01-01 sobre o HEAD
base, por revisor fora do desenho do conferidor, com pytest com
cobertura, Ruff, CodeQL e gitleaks como processo automatizado.

Desenho conferido: comando de lançamento é entrada não confiável,
parseada com shlex e teto de tamanho, e só passa com versão exata e
publicador conferido contra o registro aprovado; troca de versão ou
de publicador bloqueia. Borda HTTP exige token Bearer fora de
loopback, confere Origin em lista e não grava cabeçalho, sessão nem
token em log. Auditoria opcional guarda veredito e resumo SHA-256 do
caminho, nunca conteúdo, em arquivo 0600 onde o dono apontar.

Risco do modelo: cliente MCP puxar versão maliciosa na inicialização,
como no caso de 10/12/2026 que originou o produto. Resposta do
desenho: sem pin exato, não lança. Achado: nenhum requisito
descumprido; destinos da decisão provados por ramificação nesta
passada, inclusive comando não parseável.
