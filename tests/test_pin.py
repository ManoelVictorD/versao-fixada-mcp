from versao_fixada_mcp.pin import RegistroAprovadas, analisar_comando, conferir_configuracao


def test_sem_pin_bloqueia():
    assert analisar_comando("npx zotero-mcp-server")["veredito"] == "bloquear"
    assert analisar_comando("uvx pacote")["veredito"] == "bloquear"
    assert analisar_comando("")["veredito"] == "bloquear"


def test_com_pin_exato_permite_conferindo():
    r = analisar_comando("npx pacote@1.2.3")
    assert r["veredito"] == "permitir-conferindo-publicador"
    assert r["versao"] == "1.2.3"
    assert analisar_comando("uvx pacote==0.18.0")["versao"] == "0.18.0"


def test_latest_nao_e_pin():
    assert analisar_comando("npx pacote@latest")["veredito"] == "bloquear"


def test_configuracao_bloqueia_quem_nao_tem_pin():
    r = conferir_configuracao(
        {
            "bom": {"command": "npx", "args": ["pacote@1.0.0"]},
            "ruim": {"command": "npx", "args": ["outro"]},
        }
    )
    assert r["bloqueados"] == ["ruim"]


def test_registro_aprovada_e_troca_de_publicador():
    reg = RegistroAprovadas()
    assert reg.registrar("srv", "1.2.3", "equipe")["ok"] is True
    assert reg.conferir("srv", "1.2.3", "equipe")["veredito"] == "permitir"
    assert reg.conferir("srv", "1.2.4", "equipe")["veredito"] == "bloquear"
    assert reg.conferir("srv", "1.2.3", "atacante")["veredito"] == "bloquear"
    assert reg.registrar("srv", "latest", "equipe")["ok"] is False
