# Operação do Versão Fixada MCP

Servidor e cliente MCP de conferência de lançamento: a configuração
exige versão exata e hash quando houver, recusa lançamento sem pin
ou com troca de publicador e registra a versão aprovada por
servidor. Operar é manter o pacote, a demonstração e o registro de
versões aprovadas coerentes.

## Publicar pacote e demonstração

A demonstração sobe pelo Pages a partir da pasta de documentos. O
pacote sai do `pyproject.toml`, com a base do caso dentro dele e
lida do arquivo versionado. Antes de publicar, a suíte inteira roda:
pin, sessões, transporte HTTP, ponta a ponta por stdio e o
adversarial que tenta trocar versão e publicador sem aprovação.

## Saúde da conferência

Monitoramento horário confere a demonstração e o security.txt.
Saúde do servidor é recusar o que não está fixado e aceitar só a
versão aprovada, com sessão dentro do teto e expiração por
ociosidade funcionando. Registro de aprovação sem versão, hash ou
publicador é defeito grave, porque é esse registro que separa troca
legítima de troca silenciosa.

## Troca que passou sem pin

Incidente central do produto. O diagnóstico reproduz a configuração
que passou, em teste, e confere se a falha foi pin ausente aceito,
hash não comparado ou publicador novo tratado como igual. A correção
fica na validação do lançamento, nunca em quem chama, e a versão que
entrou sem aprovação é removida do registro de aprovadas com nota do
motivo.

## Voltar uma versão

Rollback da demonstração republica o commit anterior. Rollback do
pacote volta à versão anterior fixada por quem instala, sem apagar
o registro de versões aprovadas, que é a memória da conferência. Se
a versão nova aceitou lançamento sem pin, ela sai de circulação na
hora e só volta com o teste que refuta a troca.

## Escalação e registro

Relato de troca silenciosa vai pelo canal privado de segurança, sem
credencial e sem endereço interno. O mantenedor registra servidor
afetado, versão que passou, validação corrigida e teste que a prova;
quem opera confere a lista de aprovadas e refixa o que tiver mudado
sem aprovação registrada.
