#!/usr/bin/env python3
"""Passa traduções de um TSV (UTF-8) para a coluna PT de um lote CSV (cp1252), com checagens.

Uso:
  python preencher_lote.py trabalho/lotes/0_text2_00001-00200.csv trabalho/lotes/0_text2_00001-00200.pt.tsv [--simular]

Formato do TSV (UTF-8, uma linha por chave, separado por TAB):
  CHAVE<TAB>Texto em português

Rejeita (e lista) linhas com ";", variáveis/comandos diferentes do inglês, quantidade de § ou \\n diferente,
caracteres que não existem em cp1252 ou chave fora do lote. As aceitas são gravadas no lote.
Só altera o arquivo de lote indicado (nunca os CSVs do jogo ou do mod).
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ck2lib as L

PRONOME = re.compile(r'\.Get(HerHis|HerHim|SheHe|HersHis|HerselfHimself|PossPronoun|SubjectPronoun|ObjectPronoun|'
                     r'ReflexivePronoun|SheHeCap|HerHisCap)\]', re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lote')
    ap.add_argument('tsv')
    ap.add_argument('--simular', action='store_true', help='só mostra o que faria')
    a = ap.parse_args()

    if os.path.abspath(a.lote).startswith(os.path.abspath(L.JOGO_LOC)) or \
       os.path.abspath(a.lote).startswith(os.path.abspath(L.MOD_LOC)):
        sys.exit('Recusado: este script só grava lotes em trabalho/, nunca nos CSVs do jogo ou do mod.')

    jogo = L.carregar(L.JOGO_LOC)
    trad = {}
    for n, linha in enumerate(open(a.tsv, encoding='utf-8-sig').read().splitlines(), 1):
        if not linha.strip() or linha.startswith('#'):
            continue
        if '\t' not in linha:
            print(f'- TSV linha {n}: sem TAB, ignorada')
            continue
        k, t = linha.split('\t', 1)
        trad[k.strip()] = t.rstrip('\r\n')

    texto = open(a.lote, 'rb').read().decode('cp1252', errors='replace')
    saida, aceitas, rejeitadas = [], 0, []
    no_lote = set()
    for linha in texto.split('\r\n') if '\r\n' in texto else texto.split('\n'):
        cols = linha.split(';')
        k = cols[0].strip()
        if linha.startswith('#') or not k or k not in trad:
            saida.append(linha)
            if k and not linha.startswith('#'):
                no_lote.add(k)
            continue
        no_lote.add(k)
        pt = trad[k]
        en = L.col(jogo[k]['cols'], 1) if k in jogo else L.col(cols, 1)
        # O jogo cola o valor logo depois de prefixos como "Opinion of at least ": mantém o espaço final do inglês.
        fim_en = en[len(en.rstrip()):]
        pt = pt.rstrip() + fim_en
        prob = []
        if ';' in pt:
            prob.append('contém ";"')
        try:
            pt.encode('cp1252')
        except UnicodeEncodeError as e:
            prob.append(f'caractere fora do cp1252: {pt[e.start:e.end]!r}')
        falta = sorted(set(L.tokens(en)) - set(L.tokens(pt)))
        sobra = sorted(set(L.tokens(pt)) - set(L.tokens(en)))
        if [t for t in falta + sobra if not PRONOME.search(t)]:
            prob.append(f'variáveis/comandos: faltam {falta} sobram {sobra}')
        if pt.count('§') != en.count('§'):
            prob.append(f'§ PT={pt.count("§")} EN={en.count("§")}')
        if pt.count('\\n') != en.count('\\n'):
            prob.append('quantidade de \\n diferente')
        if not pt.strip():
            prob.append('texto vazio')
        if prob:
            rejeitadas.append((k, '; '.join(prob), pt))
            saida.append(linha)
            continue
        cols[1] = pt
        saida.append(';'.join(cols))
        aceitas += 1

    fora = sorted(set(trad) - no_lote)
    if not a.simular:
        with open(a.lote, 'w', encoding='cp1252', newline='') as f:
            f.write('\r\n'.join(saida))
    print(f'{"[SIMULAÇÃO] " if a.simular else ""}Aceitas: {aceitas} · Rejeitadas: {len(rejeitadas)} · Chaves fora do lote: {len(fora)}')
    for k, p, t in rejeitadas:
        print(f'- REJEITADA **{k}** — {p} — "{t[:80]}"')
    for k in fora:
        print(f'- FORA DO LOTE **{k}**')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    main()
