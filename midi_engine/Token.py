"""Unidade léxica extraída de uma linha de voz."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Token:
    """Representa um token extraído da linha de uma voz."""

    kind: str
    value: str
    duration_override: int | None = None