"""Conferencia de lancamento MCP: versao fixada ou nao lanca."""

from __future__ import annotations

import re
import shlex
from typing import Any

VERSAO_EXATA = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
PADROES = [
    ("npx", re.compile(r"^(?:@[^/]+/)?[a-z0-9][a-z0-9._-]*$")),
    ("uvx", re.compile(r"^[a-z0-9][a-z0-9._-]*$")),
    ("pipx", re.compile(r"^[a-z0-9][a-z0-9._-]*$")),
]


def analisar_comando(comando: str) -> dict[str, Any]:
    texto = str(comando or "").strip()[:2000]
    if not texto:
        return {"veredito": "bloquear", "motivo": "comando vazio", "pacote": None, "versao": None}
    try:
        partes = shlex.split(texto)
    except ValueError:
        return {"veredito": "bloquear", "motivo": "comando nao parseavel", "pacote": None, "versao": None}
    if not partes:
        return {"veredito": "bloquear", "motivo": "comando vazio", "pacote": None, "versao": None}
    lancador = partes[0].rsplit("/", 1)[-1]
    resto = [p for p in partes[1:] if not p.startswith("-")]
    if lancador not in ("npx", "uvx", "pipx", "python", "node") or not resto:
        return {
            "veredito": "conferir-manual",
            "motivo": f"lancador {lancador} fora do recorte",
            "pacote": resto[0] if resto else None,
            "versao": None,
        }
    alvo = resto[0]
    nome, versao = alvo, None
    if "==" in alvo:
        nome, versao = alvo.split("==", 1)
    elif "@" in alvo[1:]:
        nome, versao = alvo.rsplit("@", 1)
    elif ":" in alvo and lancador == "uvx":
        nome, versao = alvo.rsplit(":", 1)
    if versao and VERSAO_EXATA.fullmatch(versao):
        return {
            "veredito": "permitir-conferindo-publicador",
            "motivo": "versao exata fixada",
            "pacote": nome,
            "versao": versao,
        }
    return {
        "veredito": "bloquear",
        "motivo": "sem versao exata fixada: a inicializacao puxa a mais nova",
        "pacote": nome,
        "versao": versao,
    }


def conferir_configuracao(servidores: dict[str, Any]) -> dict[str, Any]:
    resultados = {}
    for nome, cfg in list(servidores.items())[:100]:
        comando = ""
        if isinstance(cfg, dict):
            comando = (
                str(cfg.get("command", ""))
                + " "
                + " ".join(str(a) for a in cfg.get("args", []) if isinstance(a, (str, int)))
            )
        resultados[str(nome)[:80]] = analisar_comando(comando)
    bloqueados = [n for n, r in resultados.items() if r["veredito"] == "bloquear"]
    return {
        "servidores": resultados,
        "bloqueados": bloqueados,
        "veredito": "bloquear" if bloqueados else "permitir-conferindo-publicador",
    }


class RegistroAprovadas:
    """Versao aprovada por servidor; troca de versao ou publicador bloqueia."""

    def __init__(self) -> None:
        self._aprovadas: dict[str, dict[str, str]] = {}

    def registrar(self, servidor: str, versao: str, publicador: str) -> dict[str, Any]:
        if not VERSAO_EXATA.fullmatch(str(versao)):
            return {"ok": False, "motivo": "versao aprovada precisa ser exata"}
        self._aprovadas[str(servidor)[:80]] = {"versao": versao, "publicador": str(publicador)[:80]}
        return {"ok": True, "servidor": servidor, "versao": versao}

    def conferir(self, servidor: str, versao: str, publicador: str) -> dict[str, Any]:
        aprovada = self._aprovadas.get(str(servidor)[:80])
        if not aprovada:
            return {"veredito": "bloquear", "motivo": "servidor sem versao aprovada registrada"}
        if aprovada["versao"] != versao:
            return {"veredito": "bloquear", "motivo": "versao diferente da aprovada"}
        if aprovada["publicador"] != str(publicador)[:80]:
            return {"veredito": "bloquear", "motivo": "troca de publicador"}
        return {"veredito": "permitir", "motivo": "versao e publicador aprovados"}
