"""Parser mínimo de frontmatter.

Stdlib apenas: o kit é entregue a clientes que podem não ter `pip`.
Cobre o subconjunto de YAML que o cérebro usa — nada além disso.
"""

_DELIM = "---"


def parse(texto):
    """Devolve (dados, corpo). Sem frontmatter válido, devolve ({}, texto)."""
    linhas = texto.splitlines()
    if not linhas or linhas[0].strip() != _DELIM:
        return {}, texto

    fim = None
    for i in range(1, len(linhas)):
        if linhas[i].strip() == _DELIM:
            fim = i
            break
    if fim is None:
        return {}, texto

    return _parse_bloco(linhas[1:fim]), "\n".join(linhas[fim + 1:])


def _parse_bloco(linhas):
    dados = {}
    i, n = 0, len(linhas)

    while i < n:
        linha = linhas[i]
        if not linha.strip() or linha.lstrip().startswith("#") or ":" not in linha:
            i += 1
            continue

        chave, _, resto = linha.partition(":")
        chave, resto = chave.strip(), resto.strip()
        i += 1

        if resto in (">", "|", ">-", "|-"):
            bloco = []
            while i < n and (not linhas[i].strip() or linhas[i][:1] in (" ", "\t")):
                if linhas[i].strip():
                    bloco.append(linhas[i].strip())
                i += 1
            dados[chave] = ("\n" if resto.startswith("|") else " ").join(bloco)

        elif resto == "":
            itens = []
            while i < n and linhas[i].lstrip().startswith("- "):
                itens.append(_valor(linhas[i].lstrip()[2:]))
                i += 1
            dados[chave] = itens

        elif resto.startswith("[") and resto.endswith("]"):
            miolo = resto[1:-1].strip()
            dados[chave] = [_valor(x) for x in miolo.split(",")] if miolo else []

        else:
            dados[chave] = _valor(resto)

    return dados


def _valor(bruto):
    bruto = bruto.strip()
    if len(bruto) >= 2 and bruto[0] == bruto[-1] and bruto[0] in "\"'":
        return bruto[1:-1]
    return bruto
