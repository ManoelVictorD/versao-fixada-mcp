"""Ferramentas MCP do governador de sessões, sem vazar sessão nem segredo."""

from __future__ import annotations

import json
from typing import Any

from . import auditoria, rate_limit
from .caso import carregar_caso, valores_publicos
from .sessoes import Configuracao, GovernadorSessoes, simular_carga
from .validation import CHAVES_PUBLICAS, PedidoSimulacao

_governador = GovernadorSessoes()


def configurar_governador(governador: GovernadorSessoes | None = None) -> GovernadorSessoes:
    global _governador
    _governador = governador if governador is not None else GovernadorSessoes()
    return _governador


def governador() -> GovernadorSessoes:
    return _governador


def _resposta(ferramenta: str, dados: dict[str, Any]) -> str:
    return json.dumps({"ferramenta": ferramenta, "ok": True, **dados}, ensure_ascii=False, sort_keys=True)


def _erro(ferramenta: str, mensagem: str) -> str:
    return json.dumps({"ferramenta": ferramenta, "ok": False, "erro": mensagem}, ensure_ascii=False, sort_keys=True)


def _sem_vaga(ferramenta: str) -> str | None:
    if rate_limit.permitir(ferramenta):
        return None
    return _erro(ferramenta, "limite de chamadas por minuto atingido, tente de novo em instantes")


def metricas_sessoes() -> str:
    ferramenta = "metricas_sessoes"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    auditoria.registrar(permitido=True, ferramenta=ferramenta, motivo="métricas lidas", caminho="metricas")
    return _resposta(ferramenta, {"metricas": _governador.metricas()})


def saude_sessoes() -> str:
    ferramenta = "saude_sessoes"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    return _resposta(
        ferramenta,
        {
            "transporte": "Streamable HTTP em /mcp, com stdio local opcional",
            "garantias": [
                "teto global e por cliente",
                "expiração por ociosidade",
                "vida máxima absoluta",
                "despejo auditado ou recusa sob pressão",
                "auditoria e métrica sem identificador de sessão em claro",
            ],
            "metricas": _governador.metricas(),
            "limites": valores_publicos().get("limites_sessao"),
        },
    )


def simular(tentativas: int = 500, teto: int = 64) -> str:
    ferramenta = "simular_carga_sessoes"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    try:
        pedido = PedidoSimulacao(tentativas=tentativas, teto=teto)
        resultado = simular_carga(pedido.tentativas, pedido.teto)
    except ValueError as exc:
        auditoria.registrar(permitido=False, ferramenta=ferramenta, motivo=str(exc), caminho="simulacao")
        return _erro(ferramenta, str(exc))
    auditoria.registrar(permitido=True, ferramenta=ferramenta, motivo="carga simulada", caminho="simulacao")
    return _resposta(ferramenta, {"simulacao": resultado})


def consultar_valor_publico(chave: str) -> str:
    ferramenta = "consultar_valor_publico"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    if chave not in CHAVES_PUBLICAS:
        return _erro(ferramenta, f"chave fora do conjunto fechado: {', '.join(CHAVES_PUBLICAS)}")
    caso = carregar_caso()
    valor = caso.get("cve") if chave == "caso_cve" else valores_publicos().get(chave)
    return _resposta(
        ferramenta,
        {"chave": chave, "valor": valor, "base_versao": caso.get("versao"), "validade_ate": caso.get("validade_ate")},
    )


def explicar_caso() -> str:
    ferramenta = "explicar_caso"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    caso = carregar_caso()
    return _resposta(
        ferramenta,
        {
            "cve": caso.get("cve"),
            "fonte": caso.get("fonte"),
            "base_versao": caso.get("versao"),
            "validade_ate": caso.get("validade_ate"),
            "defesa": "teto configurável de sessões, expiração por ociosidade, vida máxima, "
            "despejo auditado da mais ociosa ou recusa, métrica de sessão ativa e suíte de carga no CI",
        },
    )


def consultar_auditoria(limite: int = 20) -> str:
    ferramenta = "consultar_auditoria"
    if (erro := _sem_vaga(ferramenta)) is not None:
        return erro
    try:
        registros = auditoria.ultimos(limite)
        eventos = _governador.eventos(limite)
    except ValueError as exc:
        return _erro(ferramenta, str(exc))
    return _resposta(ferramenta, {"registros": registros, "eventos_sessao": eventos, "total": len(registros)})


def configurar_de_ambiente(env: dict[str, str]) -> GovernadorSessoes:
    def numero(nome: str, padrao: float) -> float:
        bruto = env.get(nome, "")
        return float(bruto) if bruto else padrao

    politica = env.get("VERSAO_FIXADA_POLITICA", "recusar")
    if politica not in ("recusar", "despejar_ociosa"):
        raise ValueError("VERSAO_FIXADA_POLITICA deve ser recusar ou despejar_ociosa")
    config = Configuracao(
        teto=int(numero("VERSAO_FIXADA_TETO", 64)),
        teto_por_cliente=int(numero("VERSAO_FIXADA_TETO_CLIENTE", 8)),
        ocioso_segundos=numero("VERSAO_FIXADA_OCIOSO_SEGUNDOS", 300),
        vida_maxima_segundos=numero("VERSAO_FIXADA_VIDA_MAXIMA_SEGUNDOS", 3600),
        politica=politica,  # type: ignore[arg-type]
        despejo_apos_ocioso_segundos=numero("VERSAO_FIXADA_DESPEJO_OCIOSO_SEGUNDOS", 60),
    )
    return configurar_governador(GovernadorSessoes(config))


from .pin import RegistroAprovadas, analisar_comando, conferir_configuracao

_registro = RegistroAprovadas()


def conferir_lancamento(comando: str) -> str:
    """Confere se o lancamento MCP tem versao exata fixada."""
    return _resposta("conferir_lancamento", analisar_comando(comando))


def conferir_config(servidores_json: str) -> str:
    """Confere a configuracao inteira de servidores MCP em JSON."""
    import json as _json

    try:
        dados = _json.loads(str(servidores_json)[:100000])
    except ValueError:
        return _erro("conferir_config", "JSON invalido")
    if not isinstance(dados, dict):
        return _erro("conferir_config", "configuracao deve ser objeto")
    return _resposta("conferir_config", conferir_configuracao(dados))


def registrar_versao_aprovada(servidor: str, versao: str, publicador: str) -> str:
    """Registra a versao aprovada por servidor, com publicador."""
    return _resposta("registrar_versao_aprovada", _registro.registrar(servidor, versao, publicador))


def conferir_versao_aprovada(servidor: str, versao: str, publicador: str) -> str:
    """Bloqueia versao ou publicador diferente do aprovado."""
    return _resposta("conferir_versao_aprovada", _registro.conferir(servidor, versao, publicador))
