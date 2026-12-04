---
name: ck2-traducao
description: Processo, regras e ferramentas para traduzir e revisar a localisation PT-BR de Crusader Kings II (mod Projeto Korazon). Use ao ver o progresso da tradução, extrair lotes do jogo para traduzir, traduzir entradas, validar ou revisar os CSVs, checar codificação, colunas, cores §, variáveis $X$ e comandos [Root.GetName], ou montar listas de correção.
---

# Tradução PT-BR do Crusader Kings II

## Estrutura do projeto (raiz = pasta que contém `.claude/`)

| Pasta | O que é | Pode alterar? |
|---|---|---|
| `Crusader Kings II/` | Jogo original (versão 3.3.3). Fonte do **inglês** em `localisation/*.csv` (124 arquivos, cerca de 92 mil chaves, cerca de 900 mil palavras) | **Nunca** |
| `Projeto Traducao/ProjetoTraducao/` | O mod. Textos em `localisation/*.csv` | Só quando o usuário pedir |
| `trabalho/lotes/` | Lotes extraídos para traduzir (rascunhos) | Sim |

O mod substitui o **inglês** pelo português: o PT-BR fica na **2ª coluna**. O jogo continua em "English" nas opções e mostra o português.

## Como o jogo escolhe o texto (essencial)

1. Um CSV do mod com o **mesmo nome** de um CSV do jogo substitui o arquivo inteiro do jogo.
2. Depois, todos os CSVs (jogo e mod) são lidos em **ordem alfabética do nome do arquivo**, e **a primeira definição de cada chave vence**. As seguintes são ignoradas.
3. Por isso os arquivos do mod começam com número (`01_…`, `0_…`): números vêm antes das letras, e os nomes do jogo começam com letra (`text1.csv`, `HolyFury.csv`, `v2_50.csv`, `z_*.csv`). Entre os do mod, `01_…04_` vêm antes de `0_…`.
4. A chave precisa ser **idêntica** à do jogo. Uma chave alterada (ex.: `AUTO_ASSIGN_COMMeERS`) não tem efeito nenhum.

## Formato de uma linha

```
CHAVE;Texto PT-BR;Français;Deutsch;;Español;;;;;;;;;x
```

- 15 campos separados por `;`, terminando em `x`. Linhas com `#` são comentários.
- O **inglês original** está no arquivo do jogo, na mesma chave. É a referência principal. FR, DE e ES ajudam quando o inglês é ambíguo.

## Regras obrigatórias

1. **Codificação Windows-1252 (ANSI)** e quebra de linha CRLF. Nunca UTF-8, nunca com BOM.
2. **Nada de `;` dentro do texto.** O `;` corta o texto ali. Use vírgula, ponto ou travessão.
3. **Uma entrada por linha**, com o `x` final. Nunca altere a chave.
4. **Preserve exatamente como no inglês**: variáveis `$NOME$`, comandos `[Root.GetTitledFirstName]` (sem espaços nem tradução dentro), quebras `\n` e códigos de cor `§Y … §!`, com a mesma quantidade e a mesma função.
5. **Pronomes**: os comandos `GetHerHis`, `GetSheHe`, `GetHerHim` etc. podem sair em PT quando a frase dispensa ("[Root.GetHerHis] sword" → "sua espada"). Comandos de gênero do FR/ES (`Get_Le_…`, `GetLeLa`, `Get_E`) **não funcionam no texto inglês**: nunca copie.
6. **Nunca use "Substituir tudo"** sem "palavra inteira" e sem conferir. Foi assim que surgiram "gree" (grande), "todComos" (todas as) e as chaves quebradas.
7. Não traduza: `WikipediaLinks.csv` (links), `z_notranslate.csv`, `commented_out_strings.csv`, `TODO.csv`, nomes de DLC (The Old Gods, Holy Fury…).

## Estilo

- Tratamento **você**, minúsculo no meio da frase. Falas de personagens em eventos podem usar registro mais formal ("Vossa Majestade", "meu senhor"), conforme o inglês.
- Termos de jogo: siga o [glossário](referencias/glossario.md). Para termos marcados com ⚠️, pergunte ao usuário ou siga o mais usado e liste para decisão.
- Nomes próprios (baronias `b_`, condados `c_`, províncias `PROV`): mantenha o nome do inglês, a menos que exista forma consagrada em português (Lisboa, Londres, Colônia, Aquitânia).
- **Maiúsculas**: rótulos curtos que estão em estilo de título no inglês ficam em estilo de título em PT ("Cultura Estrangeira", "Leis de Gênero"), que é o padrão de cerca de 80% do mod. As exceções são termos que o mod já fixou em minúscula ("casamento matrilinear") e frases que já estão em minúscula no inglês.
- Interface: textos curtos têm pouco espaço. Mantenha perto do tamanho do inglês.
- Eventos (`EVTDESC`, `EVTOPTA…`): texto narrativo. Traduza com naturalidade, não palavra por palavra. As opções costumam ser falas curtas do personagem.

## Processo de tradução

1. **Escolher o que traduzir**: `progresso_ck2.py` mostra o que falta por categoria e por arquivo. Prioridade sugerida: interface (`text1.csv`, `v2_*`), depois descrições e leis, e por fim eventos e DLCs (`HolyFury.csv` sozinho tem cerca de 228 mil palavras).
2. **Extrair um lote**: `extrair_lote.py --arquivo text1.csv --qtd 200` cria `trabalho/lotes/0_text1_00001-00200.csv` com o inglês na coluna 2, pronto para sobrepor, e um `.ref.txt` com o original.
3. **Traduzir**: o usuário sobrescreve a coluna 2 manualmente, ou o agente `tradutor-ck2` preenche um rascunho no próprio lote. Para isso ele escreve `<lote>.pt.tsv` em UTF-8 (`CHAVE<TAB>texto`) e roda `preencher_lote.py`, que confere e grava em cp1252. **Nunca grave um CSV com Write/Edit**: essas ferramentas salvam em UTF-8.
4. **Validar e revisar**: `validar_ck2.py trabalho/lotes/<lote>.csv` e o agente `revisor-ck2`.
5. **Incorporar**: o usuário confere e copia o lote para `ProjetoTraducao/localisation/`. O nome `0_…` garante que ele vença o jogo.
6. **Testar no jogo** e conferir `Documents/Paradox Interactive/Crusader Kings II/logs/error.log`.

## Ferramentas (rodar da raiz; só leem, exceto extrator e preenchedor, que só escrevem em `trabalho/`)

```
python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/progresso_ck2.py [--arquivo text2.csv]
python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/extrair_lote.py --arquivo text2.csv [--inicio 201] [--qtd 200] [--prefixo EVTDESC] [--incluir-traduzidas]
python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/buscar_termo.py "Liege" [--palavra] [--pt] [--max 40]
python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/preencher_lote.py <lote.csv> <lote.pt.tsv> [--simular]
python -I ${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts/validar_ck2.py [arquivo_ou_pasta] [--linhas A-B] [--max 0] [--sem-jogo]
```

- `extrair_lote.py` pula as chaves que já estão em algum lote de `trabalho/lotes/`. Para pegar o próximo lote, basta repetir o mesmo comando (`--inicio` só pula pendentes, não é número de linha). Os lotes se chamam `0_<arquivo>_loteNNN.csv`.
- `buscar_termo.py` mostra como um termo inglês vem sendo traduzido (mod e lotes), lado a lado com o EN. Use antes de escolher a tradução de um termo recorrente.
- Num lote, o número de linha que o validador mostra conta o cabeçalho `#CODE` (1ª entrada = linha 2).
- Os caminhos têm espaços: no Bash, use aspas. O `cd` não persiste entre chamadas, então rode da raiz com caminhos relativos.
- Para scripts próprios, use `scripts/ck2lib.py` (`sys.path.insert(0, '${CLAUDE_PLUGIN_ROOT}/skills/ck2-traducao/scripts')`):
  - `carregar(L.JOGO_LOC)` → dict `chave -> {'arq', 'linha', 'cols'}` com a definição que vale no jogo. O inglês fica em `cols[1]`.
  - `carregar_efetivo()` → o mesmo, simulando jogo + mod, com `'origem': 'mod'|'jogo'`.
  - `ler_linhas(caminho)` → `(linha, texto, cols)`, lido em cp1252. Também traz `tokens(s)`, `traduzivel(en)`, `JOGO_LOC`, `MOD_LOC` e `TRABALHO`.

O validador, sem argumentos, checa todo o mod e compara com o inglês do jogo. Ele aponta: chave inexistente ou corrompida (com a chave original sugerida), variáveis e comandos diferentes do inglês, cores, `\n`, texto não traduzido, `;` interno, duplicatas, chaves vencidas pelo jogo, mojibake e palavras quebradas. Gravidades: **ERRO** (quebra ou aparece errado no jogo), **AVISO** (confirmar lendo), **INFO** (limpeza).

O validador não julga se a tradução está **boa**. Para isso use o `revisor-ck2`.

## Situação conhecida da base (29/11/2026)

- Tradução real de cerca de 3% das entradas do jogo (cerca de 2.900). Os 01–04 também têm cerca de 9.500 nomes iguais ao inglês.
- 42 chaves corrompidas pelo "substituir tudo" (`COMMeERS`, `CeIDATE`, `gre_hunt`, `CasaOF`…) e cerca de 75 `nick_*_female` que não existem no jogo e provavelmente não têm efeito.
- 93 chaves duplicadas com textos diferentes, cerca de 20 linhas com `;` interno e 17 com acentos corrompidos.

## Regra de trabalho com o usuário

O usuário revisa e **sobrepõe as palavras manualmente**. Não edite os CSVs do mod nem do jogo sem pedido explícito. Entregue listas de correção (arquivo:linha, chave, texto atual, sugestão) ou rascunhos em `trabalho/lotes/`. Se editar, grave em cp1252 com CRLF.
