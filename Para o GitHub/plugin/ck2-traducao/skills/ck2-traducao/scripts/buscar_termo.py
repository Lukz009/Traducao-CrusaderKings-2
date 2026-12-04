#!/usr/bin/env python3
"""Busca um termo e mostra como ele aparece no inglês do jogo e na tradução PT atual, lado a lado.

Uso:
  python buscar_termo.py "Liege"              # procura no inglês do jogo e mostra o PT efetivo de cada chave
  python buscar_termo.py "suserano" --pt      # procura no texto PT do mod e lotes
  python buscar_termo.py "Plot" --max 40 --palavra

Lê tudo em cp1252 e imprime em UTF-8. Só lê.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ck2lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('termo')
    ap.add_argument('--pt', action='store_true', help='procura no texto PT (mod + lotes) em vez do inglês')
    ap.add_argument('--palavra', action='store_true', help='só palavra inteira')
    ap.add_argument('--max', type=int, default=25)
    a = ap.parse_args()

    pad = re.compile((r'\b%s\b' if a.palavra else '%s') % re.escape(a.termo), re.I)
    jogo = L.carregar(L.JOGO_LOC, ignorar=L.NAO_TRADUZIR)
    efetivo = L.carregar_efetivo()
    # traduções em lotes também contam
    lotes = {}
    for p in L.listar_csv(os.path.join(L.TRABALHO, 'lotes')):
        for _, _, c in L.ler_linhas(p):
            lotes[c[0].strip()] = (L.nome(p), L.col(c, 1))

    achados = []
    for k, o in jogo.items():
        en = L.col(o['cols'], 1)
        ef = efetivo.get(k)
        if k in lotes and lotes[k][1].strip() != en.strip():
            pt, fonte = lotes[k][1], lotes[k][0]
        elif ef and ef['origem'] == 'mod' and L.col(ef['cols'], 1).strip() != en.strip():
            pt, fonte = L.col(ef['cols'], 1), ef['arq']
        else:
            pt, fonte = '', ''
        alvo = pt if a.pt else en
        if alvo and pad.search(alvo):
            achados.append((k, en, pt, fonte))

    print(f'# "{a.termo}" no {"PT" if a.pt else "inglês"}: {len(achados)} chaves\n')
    if not a.pt:
        trad = [x for x in achados if x[2]]
        print(f'Já traduzidas: {len(trad)} · Sem tradução: {len(achados) - len(trad)}\n')
        # palavras PT mais frequentes nas traduções, para ver qual termo vem sendo usado
        cont = collections.Counter(w for x in trad for w in re.findall(r'[A-Za-zÀ-ÿ]{4,}', re.sub(r'\[[^\]]*\]|\$[^$]*\$|§.', ' ', x[2]).lower()))
        if cont:
            print('Palavras mais comuns nas traduções: ' + ', '.join(f'{w} ({n})' for w, n in cont.most_common(12)) + '\n')
    for k, en, pt, fonte in sorted(achados, key=lambda x: (not x[2], x[0]))[: a.max or None]:
        print(f'- **{k}**\n  EN: {en[:140]}\n  PT: {pt[:140] if pt else "—"}' + (f'  _({fonte})_' if fonte else ''))
    if a.max and len(achados) > a.max:
        print(f'\n… e mais {len(achados) - a.max} (use --max 0)')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    main()
