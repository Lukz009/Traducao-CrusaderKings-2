#!/usr/bin/env python3
"""Validador de localisation do Crusader Kings II (coluna PT-BR na posição do inglês).

Uso:
  python validar_ck2.py [pasta_ou_csv ...] [--max N] [--linhas 100-250] [--todas-colunas] [--sem-jogo]

Sem caminhos, valida a pasta localisation do mod. Se a pasta do jogo existir na raiz do projeto
("Crusader Kings II"), compara cada entrada com o inglês original.
Só lê os arquivos, nunca altera nada. Saída em Markdown, agrupada por gravidade.
"""
import argparse
import collections
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ck2lib as L

COLUNAS_ESPERADAS = 15  # chave;eng;fra;ger;;spa;;;;;;;;;x
CORES_VALIDAS = set("!WYRGBOPMbgrwlLsSHhTtCcEeKkDdFfJjVvAaUuXxZzQq0123456789")
PREFIXOS_NOMES = ('b_', 'c_', 'd_', 'k_', 'e_', 'PROV', 'W_')  # nomes próprios: igual ao inglês é normal

QUEBRADAS = [
    (r'[a-zà-ú]Como|Como[a-zà-ú]', 'palavra colada a "Como" (substituição "as a"→"Como")'),
    (r'\b(gree|grees|beeira|comeante|comeantes|commeer|demea[a-z]*|Esceinávia|Irlea|Holea|expeir[a-z]*|ceidat[a-z]*|mear|eamento)\b',
     'palavra quebrada pela substituição "and"→"e" (ex.: grande→gree)'),
    (r'[a-zà-ú,] Voc[êe]\b', '"Você" com maiúscula no meio da frase'),
]
PRONOME = re.compile(r'\.Get(HerHis|HerHim|SheHe|HersHis|HerselfHimself|PossPronoun|SubjectPronoun|ObjectPronoun|'
                     r'ReflexivePronoun|SheHeCap|HerHisCap)\]', re.I)
# Depois de "Ã", só bytes de continuação UTF-8 (0x80-0xBF). Letras ASCII ficam de fora: "NÃO" é português válido.
MOJIBAKE = re.compile(r'Ã[\x80-\xbf§£¡©ª³µº¢‡‰]|â€|Â[ª-ÿ]')

EN = set("""the of and to in is you your for with on are this that be by as from has have will can not his her their
which or an at it all but was were been more any when who into than then they them its our we us may must only also
cannot character characters realm title gain lose increase decrease enemy war peace owned anyone click read
company require requires""".split())
PT = set("""de do da dos das o a os as um uma e é para com não por seu sua seus suas em no na nos nas ao à que se mais
ser foi tem será pode personagem reino título você""".split())


def palavras(s):
    s = re.sub(r'§.|\$[^$]*\$|\[[^\]]*\]|\\n', ' ', s)
    return re.findall(r"[A-Za-zÀ-ÿ']+", s.lower())


def coletar(caminhos):
    arqs = []
    for c in caminhos:
        arqs += L.listar_csv(c) if os.path.isdir(c) else [c]
    return sorted(set(arqs), key=L.nome)


def sugerir_chave(k, chaves_jogo, lista_jogo):
    """Tenta desfazer substituições em massa na chave (e→and, Casa→HOUSE...) e acha a chave original."""
    trocas = [('e', 'AND'), ('e', 'and'), ('e', 'And'), ('Casa', 'HOUSE'), ('Casa', 'House'), ('Como', 'AS_A'),
              ('Gre', 'Grand'), ('gre', 'grand')]
    for de, para in trocas:
        for m in re.finditer(re.escape(de), k):
            c = k[:m.start()] + para + k[m.end():]
            if c in chaves_jogo:
                return c
    for de, para in trocas:
        c = k.replace(de, para)
        if c in chaves_jogo:
            return c
    p = difflib.get_close_matches(k, lista_jogo, n=1, cutoff=0.85)
    return p[0] if p else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('caminhos', nargs='*')
    ap.add_argument('--max', type=int, default=30, help='máx. de exemplos por categoria (0 = todos)')
    ap.add_argument('--linhas', help='intervalo de linhas, ex.: 100-250 (aplica a cada arquivo)')
    ap.add_argument('--todas-colunas', action='store_true', help='procura mojibake/quebras também nas colunas FR/DE/ES')
    ap.add_argument('--sem-jogo', action='store_true', help='não compara com o inglês do jogo')
    a = ap.parse_args()

    ini, fim = 1, 10**9
    if a.linhas:
        ini, fim = (int(x) for x in a.linhas.split('-'))

    jogo = None
    if not a.sem_jogo and os.path.isdir(L.JOGO_LOC):
        jogo = L.carregar(L.JOGO_LOC)
        lista_jogo = list(jogo)
        efetivo = L.carregar_efetivo()

    achados = collections.defaultdict(list)
    def add(grav, cat, arq, ln, chave, det=''):
        achados[(grav, cat)].append((arq, ln, chave, det))

    ocorrencias = collections.defaultdict(list)
    total = 0
    arquivos = coletar(a.caminhos or [L.MOD_LOC])
    if not arquivos:
        sys.exit('Nenhum CSV encontrado.')

    for caminho in arquivos:
        nome = L.nome(caminho)
        bruto = open(caminho, 'rb').read()
        if bruto.startswith(b'\xef\xbb\xbf'):
            add('ERRO', 'Arquivo com BOM UTF-8 (salve como ANSI/Windows-1252)', nome, 1, '-')
        try:
            bruto.decode('utf-8')
            if any(b > 127 for b in bruto):
                add('ERRO', 'Arquivo inteiro parece UTF-8 (salve como ANSI/Windows-1252)', nome, 1, '-')
        except UnicodeDecodeError:
            pass
        texto = bruto.decode('cp1252', errors='replace')
        for i, linha in enumerate(texto.split('\n'), 1):
            linha = linha.rstrip('\r')
            if not linha.strip() or linha.lstrip().startswith('#'):
                continue
            cols = linha.split(';')
            chave = cols[0]
            k = chave.strip()
            pt = cols[1] if len(cols) > 1 else ''
            ocorrencias[k].append((nome, i, pt))
            if not (ini <= i <= fim):
                continue
            total += 1
            alvo = linha if a.todas_colunas else pt

            if '�' in linha:
                add('ERRO', 'Byte inválido em cp1252', nome, i, chave)
            if chave != k or ' ' in k:
                add('ERRO', 'Espaço na chave (chave grudada no texto ou espaço extra)', nome, i, repr(chave[:70]))
            if len(cols) < 2:
                add('ERRO', 'Linha sem separador ";"', nome, i, chave, linha[:80])
                continue
            m = re.search(r';x([A-Za-z_][A-Za-z0-9_]*);', linha)
            if m:
                add('ERRO', 'Duas entradas coladas na mesma linha (falta quebra de linha)', nome, i, chave, m.group(1))
            if not pt.strip():
                add('ERRO', 'Texto PT vazio', nome, i, chave)
            if cols[-1].split('#')[0].strip().lower() != 'x':
                add('AVISO', 'Linha não termina em "x"', nome, i, chave, repr(cols[-1][:20]))
            if len(cols) > COLUNAS_ESPERADAS:
                add('ERRO', 'Colunas a mais — provável ";" dentro do texto (o jogo corta o texto ali)', nome, i, chave,
                    f'{len(cols)} colunas: …{pt[-40:]}')
            elif len(cols) < COLUNAS_ESPERADAS:
                add('INFO', 'Menos de 15 colunas (o jogo aceita, mas foge do padrão)', nome, i, chave, f'{len(cols)} colunas')

            for mm in re.finditer(r'§(.?)', pt):
                c = mm.group(1)
                if c == '' or c in '; \\':
                    add('ERRO', 'Código de cor incompleto (§ sem letra/!)', nome, i, chave, pt[max(0, mm.start()-20):mm.end()+10])
                elif c not in CORES_VALIDAS:
                    add('AVISO', 'Código de cor desconhecido', nome, i, chave, '§' + c)

            if pt.count('$') % 2:
                add('ERRO', 'Número ímpar de "$" (variável $X$ quebrada)', nome, i, chave, pt[:70])
            if pt.count('[') != pt.count(']'):
                add('ERRO', 'Colchetes [ ] desbalanceados', nome, i, chave, pt[:70])
            for mm in (re.finditer(r'\$([^$]*)\$', pt) if pt.count('$') % 2 == 0 else []):
                if re.search(r'[à-úÀ-Ú ]', mm.group(1)):
                    add('ERRO', 'Variável $..$ traduzida ou com espaço (deve ficar igual ao inglês)', nome, i, chave, mm.group(0))
            for mm in re.finditer(r'\[([^\]]*)\]', pt):
                if re.search(r'[à-úÀ-Ú ]', mm.group(1)):
                    add('ERRO', 'Comando [..] traduzido ou com espaço (deve ficar igual ao inglês)', nome, i, chave, mm.group(0))

            # ---- comparação com o inglês original do jogo
            if jogo is not None:
                orig = jogo.get(k)
                if orig is None:
                    if k not in L.CHAVES_DO_MOD and ' ' not in k:
                        s = sugerir_chave(k, jogo, lista_jogo)
                        if s:
                            add('ERRO', 'Chave não existe no jogo — provavelmente corrompida (a linha não tem efeito)', nome, i, k, f'original: {s}')
                        else:
                            add('AVISO', 'Chave não existe no jogo (sem efeito, a menos que seja chave nova do mod)', nome, i, k)
                else:
                    en = L.col(orig['cols'], 1)
                    if L.tokens(pt) != L.tokens(en):
                        falta = sorted(set(L.tokens(en)) - set(L.tokens(pt)))
                        sobra = sorted(set(L.tokens(pt)) - set(L.tokens(en)))
                        det = f'faltam {falta} · sobram {sobra}' if (falta or sobra) else 'quantidade diferente'
                        if (falta or sobra) and all(PRONOME.search(t) for t in falta + sobra):
                            add('AVISO', 'Só pronomes do inglês diferentes (normal em PT se a frase ficou correta)', nome, i, k, det)
                        else:
                            add('ERRO', 'Variáveis/comandos diferentes do inglês', nome, i, k, det)
                    if pt.count('§') != en.count('§'):
                        add('AVISO', 'Quantidade de códigos de cor § diferente do inglês', nome, i, k,
                            f'PT={pt.count("§")} EN={en.count("§")}')
                    if pt.count('\\n') != en.count('\\n'):
                        add('AVISO', 'Quantidade de \\n diferente do inglês', nome, i, k,
                            f'PT={pt.count(chr(92)+"n")} EN={en.count(chr(92)+"n")}')
                    if pt.strip() == en.strip() and L.traduzivel(en):
                        if k.startswith(PREFIXOS_NOMES):
                            add('INFO', 'Nome igual ao inglês (normal para nomes próprios; confira se há forma em PT)', nome, i, k, pt[:50])
                        else:
                            add('AVISO', 'Texto idêntico ao inglês (não traduzido)', nome, i, k, pt[:70])
                    elif len(en) >= 4 and len(en) <= 40 and len(pt) > 1.8 * len(en):
                        add('INFO', 'Texto curto muito maior que o inglês (pode não caber na interface)', nome, i, k,
                            f'"{pt[:40]}" vs EN "{en}"')
                    # quem vence se este arquivo estiver na pasta do mod (lotes são simulados como se já estivessem lá)
                    ef = efetivo.get(k)
                    if ef and ef['arq'] != nome and ef['arq'] < nome:
                        if ef['origem'] == 'jogo':
                            add('ERRO', 'O arquivo do jogo vence esta chave (o texto PT nunca aparece)', nome, i, k,
                                f'vence {ef["arq"]}')
                        else:
                            add('AVISO', 'Outro arquivo do mod define esta chave antes (o texto dele é que aparece)', nome, i, k,
                                f'vence {ef["arq"]}:{ef["linha"]} — "{L.col(ef["cols"], 1)[:50]}"')
            else:
                ref = next((cols[j] for j in (5, 2) if len(cols) > j and cols[j].strip()), None)
                if ref is not None:
                    vp = sorted(set(re.findall(r'\$[A-Za-z_0-9|%+\-=.]+\$', pt)))
                    vr = sorted(set(re.findall(r'\$[A-Za-z_0-9|%+\-=.]+\$', ref)))
                    if vp != vr:
                        add('AVISO', 'Variáveis $..$ diferentes da coluna ES/FR', nome, i, chave, f'PT={vp} REF={vr}')

            if MOJIBAKE.search(alvo):
                add('ERRO', 'Acentos corrompidos (texto UTF-8 colado em arquivo cp1252: "Ã§", "Ã£"…)', nome, i, chave,
                    MOJIBAKE.search(alvo).group(0) + ' … ' + pt[:60])
            for pad, desc in QUEBRADAS:
                mm = re.search(pad, alvo)
                if mm:
                    add('ERRO', desc, nome, i, chave, alvo[max(0, mm.start()-25):mm.end()+20])
            if jogo is None:
                w = palavras(pt)
                if len(w) >= 2:
                    e = sum(x in EN for x in w); p = sum(x in PT for x in w)
                    if e >= 2 and e > p:
                        add('AVISO', 'Texto provavelmente ainda em inglês', nome, i, chave, pt[:80])
            if '  ' in pt.replace('\\n', ''):
                add('INFO', 'Espaço duplo', nome, i, chave, pt[:60])
            if re.search(r'(?<!\.)\.\.(?!\.)', pt):
                add('INFO', 'Ponto duplo ".."', nome, i, chave, pt[-40:])
            if pt != pt.rstrip() and not pt.endswith('\\n'):
                add('INFO', 'Espaço no fim do texto', nome, i, chave)

    for chave, occ in ocorrencias.items():
        if len(occ) < 2 or not any(ini <= o[1] <= fim for o in occ):
            continue
        vence = occ[0]
        det = ' | '.join(f'{o[0]}:{o[1]}' for o in occ) + f'  → vale {vence[0]}:{vence[1]}'
        if len({o[2] for o in occ}) > 1:
            add('ERRO', 'Chave duplicada com textos DIFERENTES (o jogo usa só a primeira)', vence[0], vence[1], chave, det)
        else:
            add('INFO', 'Chave duplicada com o mesmo texto (pode apagar as extras)', vence[0], vence[1], chave, det)
    ci = collections.defaultdict(list)
    for k in ocorrencias:
        ci[k.lower()].append(k)
    for v in ci.values():
        if len(v) > 1 and any(ini <= o[1] <= fim for k in v for o in ocorrencias[k]):
            o = ocorrencias[v[0]][0]
            add('INFO', 'Chaves que só diferem em maiúsculas/minúsculas', o[0], o[1], ' / '.join(v))

    ordem = {'ERRO': 0, 'AVISO': 1, 'INFO': 2}
    print('# Relatório de validação CK2\n')
    print(f'Arquivos: {", ".join(L.nome(x) for x in arquivos)}  ')
    print(f'Comparação com o inglês do jogo: {"sim" if jogo is not None else "não"}  ')
    print(f'Entradas verificadas: {total}' + (f' (linhas {ini}-{fim})' if a.linhas else '') + '\n')
    print('| Gravidade | Categoria | Qtd |\n|---|---|---|')
    cats = sorted(achados, key=lambda k: (ordem[k[0]], -len(achados[k])))
    for k in cats:
        print(f'| {k[0]} | {k[1]} | {len(achados[k])} |')
    for k in cats:
        lst = achados[k]
        print(f'\n## [{k[0]}] {k[1]} — {len(lst)}\n')
        for arq, ln, chave, det in (lst if a.max == 0 else lst[:a.max]):
            print(f'- `{arq}:{ln}` **{chave}**' + (f' — {det}' if det else ''))
        if a.max and len(lst) > a.max:
            print(f'- … e mais {len(lst) - a.max} (use --max 0 para ver todos)')
    if not achados:
        print('\nNenhum problema encontrado.')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    main()
