"""Cobertura de ramificacoes (A204, ESP-14) sobre analisar_comando.

Todos os destinos da decisao: vazio, nao parseavel, lancador fora do
recorte, pin por igual, por arroba e por dois pontos, e sem pin.
"""

from pathlib import Path

from versao_fixada_mcp.pin import analisar_comando

RAIZ = Path(__file__).resolve().parents[1]


def test_vazio_e_so_espaco_bloqueiam():
    assert analisar_comando("")["veredito"] == "bloquear"
    assert analisar_comando("   ")["veredito"] == "bloquear"


def test_comando_nao_parseavel_bloqueia_sem_lancar():
    assert analisar_comando('npx "pacote')["veredito"] == "bloquear"


def test_lancador_fora_do_recorte_pede_conferencia_manual():
    r = analisar_comando("curl https://exemplo.invalid/x.sh")
    assert r["veredito"] == "conferir-manual"
    assert analisar_comando("npx")["veredito"] == "conferir-manual"


def test_pin_exato_por_igual_arroba_e_dois_pontos_permite():
    assert analisar_comando("uvx pacote==1.2.3")["veredito"] == "permitir-conferindo-publicador"
    assert analisar_comando("npx pacote@1.2.3")["versao"] == "1.2.3"
    assert analisar_comando("uvx pacote:1.2.3")["versao"] == "1.2.3"
    assert analisar_comando("pipx pacote==0.18.1")["pacote"] == "pacote"


def test_sem_pin_ou_versao_vaga_bloqueia():
    assert analisar_comando("npx pacote")["veredito"] == "bloquear"
    assert analisar_comando("npx pacote@latest")["veredito"] == "bloquear"
    assert analisar_comando("uvx pacote==1.2")["veredito"] == "bloquear"


def test_escopo_e_flag_nao_confunde_o_alvo():
    r = analisar_comando("npx -y @escopo/pacote@2.0.0")
    assert r["veredito"] == "permitir-conferindo-publicador"
    assert r["pacote"] == "@escopo/pacote"


def test_artefatos_da_passada_presentes():
    assert "PW.2" in (RAIZ / "docs/REVISAO-DESENHO-SEGURANCA.md").read_text()
    assert "DiRT" in (RAIZ / "docs/SLO.md").read_text()
    assert "2027-01-01" in (RAIZ / "docs/ESPECIALISTAS.md").read_text()
