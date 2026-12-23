#!/usr/bin/env python3
"""
Candidatura Tracker — organize processos seletivos pelo terminal.

Projeto de estudos em Python (somente biblioteca padrão) para praticar
fundamentos de programação, estruturas de dados, arquivos JSON e testes.

Exemplos:
    python3 tracker.py adicionar "Empresa Exemplo" "Estágio Dev" --prazo 2027-01-25
    python3 tracker.py listar
    python3 tracker.py etapa 1 "Teste de lógica"
    python3 tracker.py prazos --dias 7
"""

import argparse
import json
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

ARQUIVO_PADRAO = Path("candidaturas.json")


@dataclass
class Candidatura:
    empresa: str
    vaga: str
    etapa: str = "Cadastro"
    prazo: str = ""  # formato AAAA-MM-DD, vazio quando não há prazo
    observacoes: str = ""
    historico: list = field(default_factory=list)


def carregar(caminho: Path) -> list:
    """Lê as candidaturas do arquivo JSON (lista vazia se não existir)."""
    if not caminho.exists():
        return []
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    return [Candidatura(**item) for item in dados]


def salvar(candidaturas: list, caminho: Path) -> None:
    dados = [asdict(c) for c in candidaturas]
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def adicionar(candidaturas: list, empresa: str, vaga: str, prazo: str = "") -> Candidatura:
    if prazo:
        date.fromisoformat(prazo)  # valida o formato AAAA-MM-DD
    nova = Candidatura(empresa=empresa, vaga=vaga, prazo=prazo)
    nova.historico.append(f"{date.today().isoformat()} — candidatura criada")
    candidaturas.append(nova)
    return nova


def atualizar_etapa(candidaturas: list, indice: int, nova_etapa: str) -> Candidatura:
    """Atualiza a etapa usando índice começando em 1 (como aparece na listagem)."""
    candidatura = candidaturas[indice - 1]
    candidatura.etapa = nova_etapa
    candidatura.historico.append(f"{date.today().isoformat()} — etapa: {nova_etapa}")
    return candidatura


def prazos_proximos(candidaturas: list, dias: int = 7, hoje: date = None) -> list:
    """Retorna candidaturas com prazo entre hoje e hoje + dias, ordenadas."""
    hoje = hoje or date.today()
    proximas = []
    for candidatura in candidaturas:
        if not candidatura.prazo:
            continue
        prazo = date.fromisoformat(candidatura.prazo)
        if 0 <= (prazo - hoje).days <= dias:
            proximas.append(candidatura)
    return sorted(proximas, key=lambda c: c.prazo)


def formatar(candidaturas: list) -> str:
    if not candidaturas:
        return "Nenhuma candidatura registrada ainda."
    linhas = []
    for i, c in enumerate(candidaturas, start=1):
        prazo = f" | prazo: {c.prazo}" if c.prazo else ""
        linhas.append(f"{i}. {c.empresa} — {c.vaga} | etapa: {c.etapa}{prazo}")
    return "\n".join(linhas)


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize suas candidaturas a vagas e estágios.")
    parser.add_argument("--arquivo", default=str(ARQUIVO_PADRAO), help="arquivo JSON de dados")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_add = sub.add_parser("adicionar", help="adiciona uma candidatura")
    p_add.add_argument("empresa")
    p_add.add_argument("vaga")
    p_add.add_argument("--prazo", default="", help="prazo no formato AAAA-MM-DD")

    sub.add_parser("listar", help="lista todas as candidaturas")

    p_etapa = sub.add_parser("etapa", help="atualiza a etapa de uma candidatura")
    p_etapa.add_argument("indice", type=int, help="número mostrado na listagem")
    p_etapa.add_argument("nova_etapa")

    p_prazos = sub.add_parser("prazos", help="mostra prazos próximos")
    p_prazos.add_argument("--dias", type=int, default=7)

    args = parser.parse_args()
    caminho = Path(args.arquivo)
    candidaturas = carregar(caminho)

    if args.comando == "adicionar":
        nova = adicionar(candidaturas, args.empresa, args.vaga, args.prazo)
        salvar(candidaturas, caminho)
        print(f"Adicionada: {nova.empresa} — {nova.vaga}")
    elif args.comando == "listar":
        print(formatar(candidaturas))
    elif args.comando == "etapa":
        atualizada = atualizar_etapa(candidaturas, args.indice, args.nova_etapa)
        salvar(candidaturas, caminho)
        print(f"{atualizada.empresa}: etapa atualizada para '{atualizada.etapa}'")
    elif args.comando == "prazos":
        proximas = prazos_proximos(candidaturas, dias=args.dias)
        if proximas:
            print(f"Prazos nos próximos {args.dias} dias:")
            print(formatar(proximas))
        else:
            print(f"Nenhum prazo nos próximos {args.dias} dias.")


if __name__ == "__main__":
    main()
