#!/usr/bin/env python3
"""Progresso da tradução: quanto do texto do jogo já aparece em PT-BR.

Uso:
  python progresso_ck2.py                    # resumo por arquivo do jogo e por categoria
  python progresso_ck2.py --arquivo text2.csv [--max 50]   # lista o que falta naquele arquivo

Uma entrada conta como traduzida quando o texto que o jogo mostra vem do mod e é diferente do inglês.
Só lê os arquivos.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ck2lib as L

CATEGORIAS = [
    (r'^b_', 'Baronias (nomes)'), (r'^c_', 'Condados (nomes)'), (r'^d_', 'Ducados (nomes)'),
    (r'^k_', 'Reinos (nomes)'), (r'^e_', 'Impérios (nomes)'), (r'^PROV', 'Províncias (nomes)'),
    (r'^EVTDESC', 'Eventos: descrição'), (r'^EVTOPT', 'Eventos: opções'), (r'^EVTNAME', 'Eventos: título'),
    (r'^EVTTOOLTIP', 'Eventos: tooltips'), (r'^(String|string)_', 'Textos customizáveis (String_)'),
    (r'^nick_', 'Apelidos'), (r'^opinion_', 'Modificadores de opinião'), (r'(_desc|_DESC)$', 'Descrições'),
]


def categoria(k):
    for p, n in CATEGORIAS:
        if re.search(p, k):
            return n
    return 'Interface e outros'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arquivo', help='arquivo do jogo para listar o que falta')
    ap.add_argument('--max', type=int, default=50)
    a = ap.parse_args()
    if not os.path.isdir(L.JOGO_LOC):
        sys.exit(f'Pasta do jogo não encontrada: {L.JOGO_LOC}')

    jogo = L.carregar(L.JOGO_LOC, ignorar=L.NAO_TRADUZIR)
    efetivo = L.carregar_efetivo()

    por_arq = collections.defaultdict(lambda: [0, 0, 0, 0])  # trad, total, pal_trad, pal_total
    por_cat = collections.defaultdict(lambda: [0, 0, 0, 0])
    faltando = []
    for k, o in jogo.items():
        en = L.col(o['cols'], 1)
        if not L.traduzivel(en):
            continue
        ef = efetivo.get(k)
        trad = ef is not None and ef['origem'] == 'mod' and L.col(ef['cols'], 1).strip() != en.strip()
        w = L.palavras_en(en)
        for d in (por_arq[o['arq']], por_cat[categoria(k)]):
            d[0] += trad; d[1] += 1; d[2] += w if trad else 0; d[3] += w
        if a.arquivo and o['arq'] == a.arquivo and not trad:
            faltando.append((o['linha'], k, en))

    if a.arquivo:
        print(f'# Faltando em {a.arquivo}: {len(faltando)} entradas\n')
        for ln, k, en in sorted(faltando)[: (a.max or None)]:
            print(f'- `{a.arquivo}:{ln}` **{k}** — {en[:100]}')
        if a.max and len(faltando) > a.max:
            print(f'- … e mais {len(faltando) - a.max}')
        return

    T = [sum(v[i] for v in por_arq.values()) for i in range(4)]
    print('# Progresso da tradução PT-BR\n')
    print(f'- Entradas traduzidas: **{T[0]} de {T[1]}** ({100*T[0]/T[1]:.1f}%)')
    print(f'- Palavras traduzidas: **{T[2]} de {T[3]}** ({100*T[2]/T[3]:.1f}%)')
    print(f'- Ignorados (não precisam de tradução): {", ".join(sorted(L.NAO_TRADUZIR))}\n')
    print('## Por categoria\n\n| Categoria | Entradas | % | Palavras | % |\n|---|---|---|---|---|')
    for n, v in sorted(por_cat.items(), key=lambda x: -x[1][3]):
        print(f'| {n} | {v[0]}/{v[1]} | {100*v[0]/v[1]:.0f}% | {v[2]}/{v[3]} | {100*v[2]/max(1,v[3]):.0f}% |')
    print('\n## Por arquivo do jogo (ordenado por palavras restantes)\n\n| Arquivo | Entradas | % | Palavras faltando |\n|---|---|---|---|')
    for n, v in sorted(por_arq.items(), key=lambda x: -(x[1][3] - x[1][2])):
        print(f'| {n} | {v[0]}/{v[1]} | {100*v[0]/v[1]:.0f}% | {v[3]-v[2]} |')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    main()
