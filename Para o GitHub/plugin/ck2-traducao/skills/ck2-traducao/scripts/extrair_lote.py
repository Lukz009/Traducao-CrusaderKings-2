#!/usr/bin/env python3
"""Cria um lote de tradução a partir de um arquivo do jogo, pronto para sobrepor o inglês pelo português.

Uso:
  python extrair_lote.py --arquivo text2.csv [--inicio 1] [--qtd 200] [--prefixo EVTDESC] [--incluir-traduzidas]

Gera trabalho/lotes/0_<arquivo>_<inicio>-<fim>.csv em cp1252 com o mesmo formato do jogo:
  CHAVE;<inglês — sobrescreva com o PT>;FR;DE;;ES;;;;;;;;;x
Se a chave já tem tradução no mod, a coluna 2 vem com o PT atual (com --incluir-traduzidas).
Por padrão só entram entradas ainda não traduzidas e cuja definição vale naquele arquivo.
Também gera um .ref.txt ao lado, com o inglês original de cada chave, para consulta.
Nunca altera os CSVs do jogo nem do mod.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ck2lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arquivo', required=True, help='arquivo do jogo, ex.: text2.csv')
    ap.add_argument('--inicio', type=int, default=1,
                    help='pula as N-1 primeiras PENDENTES (não é número de linha). Normalmente deixe 1: '
                         'entradas que já estão em algum lote de trabalho/lotes não contam como pendentes')
    ap.add_argument('--incluir-em-lotes', action='store_true', help='não pula chaves que já estão em lotes existentes')
    ap.add_argument('--qtd', type=int, default=200, help='quantas entradas no lote')
    ap.add_argument('--prefixo', help='só chaves que começam com este prefixo')
    ap.add_argument('--incluir-traduzidas', action='store_true', help='inclui também as já traduzidas (para revisão)')
    ap.add_argument('--saida', help='caminho do lote (padrão: trabalho/lotes/...)')
    a = ap.parse_args()

    origem = os.path.join(L.JOGO_LOC, a.arquivo)
    if not os.path.isfile(origem):
        sys.exit(f'Arquivo do jogo não encontrado: {origem}')
    jogo = L.carregar(L.JOGO_LOC)
    efetivo = L.carregar_efetivo()

    pasta_lotes = os.path.join(L.TRABALHO, 'lotes')
    em_lotes = set()
    if not a.incluir_em_lotes:
        for p in L.listar_csv(pasta_lotes):
            em_lotes |= {c[0].strip() for _, _, c in L.ler_linhas(p)}

    pendentes = []
    pulou_lotes = 0
    for i, linha, cols in L.ler_linhas(origem):
        k = cols[0].strip()
        if jogo[k]['arq'] != a.arquivo or jogo[k]['linha'] != i:
            continue  # definida antes em outro arquivo: editar lá
        if k in em_lotes:
            pulou_lotes += 1
            continue
        if a.prefixo and not k.startswith(a.prefixo):
            continue
        en = L.col(cols, 1)
        if not L.traduzivel(en):
            continue
        ef = efetivo.get(k)
        trad = ef is not None and ef['origem'] == 'mod' and L.col(ef['cols'], 1).strip() != en.strip()
        if trad and not a.incluir_traduzidas:
            continue
        novo = list(cols)
        if trad:
            novo[1] = L.col(ef['cols'], 1)
        while len(novo) < 15:
            novo.insert(-1, '')
        if novo[-1].strip().lower() != 'x':
            novo.append('x')
        pendentes.append((k, en, ';'.join(novo), L.col(cols, 5), L.col(ef['cols'], 1) if trad else ''))

    lote = pendentes[a.inicio - 1: a.inicio - 1 + a.qtd]
    if not lote:
        sys.exit(f'Nada pendente em {a.arquivo} a partir da posição {a.inicio} (total pendente: {len(pendentes)}).')
    fim = a.inicio + len(lote) - 1
    base = os.path.splitext(a.arquivo)[0].replace(' ', '_')
    saida = a.saida
    if not saida:
        n = 1
        while True:
            saida = os.path.join(pasta_lotes, f'0_{base}_lote{n:03d}.csv')
            if not os.path.exists(saida):
                break
            n += 1
    L.gravar_cp1252(saida, [l for _, _, l, _, _ in lote])
    with open(os.path.splitext(saida)[0] + '.ref.txt', 'w', encoding='utf-8') as f:
        for k, en, _, es, pt in lote:
            f.write(f'{k}\n  EN: {en}\n' + (f'  ES: {es}\n' if es.strip() else '') + (f'  PT atual: {pt}\n' if pt else '') + '\n')
    palavras = sum(L.palavras_en(x[1]) for x in lote)
    print(f'Lote criado: {saida}')
    print(f'Entradas: {len(lote)} de {len(pendentes)} pendentes em {a.arquivo}'
          + (f' ({pulou_lotes} já estão em lotes de trabalho/lotes e foram puladas)' if pulou_lotes else ''))
    print(f'Palavras em inglês: {palavras}')
    print('Obs.: o número de linha que o validador mostra num lote conta o cabeçalho #CODE (1ª entrada = linha 2).')
    if fim < len(pendentes):
        extra = f' --prefixo {a.prefixo}' if a.prefixo else ''
        print(f'Próximo lote: python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/extrair_lote.py --arquivo {a.arquivo} --qtd {a.qtd}{extra}')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    main()
