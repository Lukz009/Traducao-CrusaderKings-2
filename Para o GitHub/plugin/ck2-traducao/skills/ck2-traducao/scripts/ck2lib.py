"""Funções comuns para os scripts de tradução do CK2 (leitura de CSVs cp1252, ordem de carga, caminhos)."""
import glob
import os
import re

def _achar_raiz():
    """Raiz do projeto: variável CK2_RAIZ, ou a pasta atual (ou uma acima dela) que contém 'Crusader Kings II'."""
    if os.environ.get('CK2_RAIZ'):
        return os.path.abspath(os.environ['CK2_RAIZ'])
    p = os.getcwd()
    while True:
        if os.path.isdir(os.path.join(p, 'Crusader Kings II')):
            return p
        pai = os.path.dirname(p)
        if pai == p:
            return os.getcwd()
        p = pai


RAIZ = _achar_raiz()
JOGO_LOC = os.path.join(RAIZ, 'Crusader Kings II', 'localisation')
MOD_LOC = os.path.join(RAIZ, 'Projeto Traducao', 'ProjetoTraducao', 'localisation')
TRABALHO = os.path.join(RAIZ, 'trabalho')

# Arquivos do jogo que não precisam de tradução
NAO_TRADUZIR = {'WikipediaLinks.csv', 'z_notranslate.csv', 'TODO.csv', 'commented_out_strings.csv',
                'z_proofreading_temp.csv'}
# Chaves próprias do mod (não existem no jogo, mas são válidas)
CHAVES_DO_MOD = {'KORAZON_PATCH_NOTES'}

TOKEN = re.compile(r'\$[^$\s;]+\$|\[[^\]]+\]')


def nome(p):
    return os.path.basename(p)


def listar_csv(pasta):
    """CSVs na ordem em que o CK2 carrega (alfabética pelo nome do arquivo)."""
    return sorted(glob.glob(os.path.join(pasta, '*.csv')), key=lambda p: nome(p))


def ler_linhas(caminho):
    """Gera (num_linha, linha_crua, colunas) das entradas válidas (ignora vazias e comentários)."""
    texto = open(caminho, 'rb').read().decode('cp1252', errors='replace')
    for i, linha in enumerate(texto.split('\n'), 1):
        linha = linha.rstrip('\r')
        if not linha.strip() or linha.lstrip().startswith('#'):
            continue
        cols = linha.split(';')
        if not cols[0].strip():
            continue
        yield i, linha, cols


def carregar(pasta, ignorar=()):
    """Retorna dict chave -> {'arq','linha','cols'} com a ocorrência que VALE no jogo (a primeira lida)."""
    vence = {}
    for caminho in listar_csv(pasta):
        if nome(caminho) in ignorar:
            continue
        for i, _, cols in ler_linhas(caminho):
            k = cols[0].strip()
            if k not in vence:
                vence[k] = {'arq': nome(caminho), 'linha': i, 'cols': cols}
    return vence


def carregar_efetivo(jogo=JOGO_LOC, mod=MOD_LOC):
    """Simula o que o jogo mostra: arquivos do mod com o mesmo nome substituem os do jogo;
    depois todos são lidos em ordem alfabética e a primeira definição de cada chave vence.
    Retorna dict chave -> {'arq','linha','cols','origem': 'mod'|'jogo'}."""
    arquivos = {nome(p): ('jogo', p) for p in listar_csv(jogo)}
    for p in listar_csv(mod):
        arquivos[nome(p)] = ('mod', p)
    vence = {}
    for n in sorted(arquivos):
        origem, p = arquivos[n]
        for i, _, cols in ler_linhas(p):
            k = cols[0].strip()
            if k not in vence:
                vence[k] = {'arq': n, 'linha': i, 'cols': cols, 'origem': origem}
    return vence


def col(cols, i):
    return cols[i] if len(cols) > i else ''


def tokens(s):
    return sorted(TOKEN.findall(s))


def palavras_en(s):
    s = re.sub(r'§.|\$[^$]*\$|\[[^\]]*\]|\\n', ' ', s)
    return len(re.findall(r"[A-Za-z']+", s))


def gravar_cp1252(caminho, linhas, cabecalho='#CODE;ENGLISH;FRENCH;GERMAN;;SPANISH;;;;;;;;;x'):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='cp1252', errors='replace', newline='\r\n') as f:
        if cabecalho:
            f.write(cabecalho + '\n')
        for l in linhas:
            f.write(l + '\n')


def traduzivel(en):
    """True se o texto tem palavras fora de $VAR$, [comandos], códigos § e \n (ex.: '$LIST$.' não tem)."""
    return bool(re.search(r'[A-Za-z]{2,}', re.sub(r'§.|\$[^$]*\$|\[[^\]]*\]|\\n', ' ', en)))
