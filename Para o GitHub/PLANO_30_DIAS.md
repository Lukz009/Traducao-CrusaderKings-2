# Plano de 30 dias: tradução PT-BR do Crusader Kings II

**Período:** 04/12/2026 a 02/01/2027
**Meta do mês:** corrigir a base atual, publicar no GitHub e traduzir **toda a interface do jogo base**. O jogo inteiro fica como roteiro de longo prazo, no fim deste arquivo.

## Onde estamos (medido em 03/12/2026)

| Item | Situação |
|---|---|
| Tradução geral | 3.888 de 84.450 entradas (4,6%), 27 mil de 860 mil palavras (3,2%) |
| Interface do jogo base (`text*`, `v1_*`, `v2_*`, `v3_*`) | **10.864 entradas faltando, cerca de 56 mil palavras.** É a meta do mês |
| Interface das DLCs | 12.553 entradas, 99 mil palavras |
| Descrições (leis, títulos, traços) | 4.067 entradas, 83 mil palavras (1.413 do jogo base) |
| Eventos | 29.834 entradas, **550 mil palavras** (64% de todo o texto) |
| Lotes prontos | `0_ui_lote001`–`004`, `0_text1_00001`, `0_text8_lote001`: cerca de 1.730 entradas traduzidas |
| Lotes extraídos e vazios | `0_ui_lote005`–`008` (1.600 entradas) |
| Erros na base | **241 linhas** com ERRO no validador, listadas em [trabalho/correcoes/01_ERROS_corrigir_primeiro.md](trabalho/correcoes/01_ERROS_corrigir_primeiro.md) |

Por que só a interface em 30 dias: os eventos sozinhos têm 550 mil palavras. Mesmo com rascunho automático, a revisão humana rende de 3 a 5 mil palavras por dia em texto narrativo, o que dá de 4 a 6 meses só de eventos. A interface é curta, aparece em toda partida e rende de 400 a 800 entradas revisadas por dia.

## Rotina diária (cerca de 2 horas)

1. **Extrair** o próximo lote de interface (400 entradas):
   ```
   python -I .claude/skills/ck2-traducao/scripts/extrair_interface.py --qtd 400
   ```
2. **Rascunho**: pedir ao agente `tradutor-ck2` para traduzir o lote (ele segue o glossário e o [guia de estilo](.claude/skills/ck2-traducao/referencias/estilo_portugues.md)).
3. **Validar**: `validar_ck2.py trabalho/lotes/<lote>.csv` e corrigir os ERROS.
4. **Revisar à mão** no Notepad++ (codificação ANSI), sobrescrevendo a coluna 2. Use o checklist do fim do guia de estilo.
5. **Revisão final** com o agente `revisor-ck2` (lista de correções).
6. **Montar o arquivo de teste**: `montar_mod.py` atualiza `ProjetoTraducao/localisation/00_traducao_lotes.csv`.
7. **Commit** no Git com a mensagem `Lote ui_NNN: <resumo>`.

Uma vez por semana: abrir o jogo, passear pelas telas traduzidas e conferir `Documents/Paradox Interactive/Crusader Kings II/logs/error.log`.

## Semana 1 (04/12 a 10/12): arrumar a casa e publicar

| Dia | Tarefa | Pronto quando |
|---|---|---|
| 04/12 | Criar o repositório no GitHub, primeiro push (ver [README](README.md)) | Repositório on-line, sem a pasta do jogo |
| 05/12 | Corrigir as **42 chaves corrompidas** e as **20 linhas com `;`** | Essas seções somem do validador |
| 06/12 | Corrigir palavras quebradas ("gree", "Como" colado: 43 linhas) e os **17 acentos corrompidos** | Seções zeradas |
| 07/12 | Resolver as **95 duplicatas com textos diferentes** (escolher o texto e apagar a outra) e os ERROS restantes | Validador sem nenhum ERRO |
| 08/12 | Decidir os termos ⚠️ do glossário (Liege, Holding, Suitor e outros) | Glossário sem ⚠️ nos termos de interface |
| 09/12 | Traduzir e revisar `0_ui_lote005` | Lote validado |
| 10/12 | `0_ui_lote006` + **teste no jogo** + tag `v1.7.0-alpha` | `error.log` sem erros novos |

## Semana 2 (11/12 a 17/12): interface principal

Meta: **8 lotes** (cerca de 3.200 entradas), `007` a `014` (um dia com lote duplo). Inclui o restante do `text1.csv`, que tem as telas principais (personagem, título, militar, intriga, diplomacia).

- Diariamente: pelo menos 1 lote completo (rascunho, validação, revisão, commit).
- 17/12: teste no jogo e lista de textos que estouram o espaço da interface (o validador aponta como INFO "Texto curto muito maior que o inglês").

## Semana 3 (18/12 a 24/12): interface das expansões do jogo base (`v1_*`, `v2_*`, `v3_*`)

Meta: **8 lotes** (cerca de 3.200 entradas), `015` a `022`.

- 24/12: dia leve, só revisão do que ficou para trás.
- Tag `v1.7.0-beta` com tudo o que foi revisado.

## Semana 4 (25/12 a 02/01): fechar a interface base

Meta: **9 lotes** (cerca de 3.600 entradas), `023` a `031`. Com eles a interface do jogo base termina (10.864 entradas = 27 lotes de 400, do `005` ao `031`).

- 25/12 e 01/01: folga.
- 31/12: revisão de consistência: rodar `buscar_termo.py` nos 20 termos mais usados e unificar.
- 02/01: teste completo no jogo (iniciar partida, abrir todas as abas), validador sem ERRO, **release `v1.7.0`** no GitHub com o mod zipado.

**Se sobrar tempo:** começar as **1.413 descrições do jogo base** (leis, títulos, traços), que são o próximo passo natural.

## Reserva para atrasos

O plano pede 27 lotes em cerca de 24 dias úteis, então é apertado: cerca de 1,1 lote por dia. Se atrasar, a ordem de corte é: deixar `v3_*` e textos de configuração raramente vistos para janeiro, sem pular o teste semanal no jogo.

## Como o livro de português entra no trabalho

O PDF **Língua Portuguesa e Literatura** (SEED-PR, 2006) é um livro de leitura e discurso, não uma gramática. Dele saiu o [guia de estilo](.claude/skills/ck2-traducao/referencias/estilo_portugues.md), que os agentes tradutor e revisor agora leem antes de trabalhar:

- **Cap. 16, Vírgulas e Significado**: vocativo e aposto entre vírgulas, nada entre sujeito e verbo, sem a vírgula de Oxford do inglês.
- **Cap. 13, Variação Linguística, e cap. 12**: registro adequado a quem fala (interface neutra, narrador culto, nobres formais, camponeses coloquiais).
- **Cap. 2, Linguagem Jurídica**: leis do jogo em frases curtas e claras, sem "dar-se-á".
- **Caps. 6 e 14, Palavras e Múltiplas Significações**: palavras do jogo com sentido próprio (title, court, claim, holding).
- **Cap. 10, Quem conta um conto**: narrativa dos eventos, para a fase de longo prazo.

Cuidado: o livro usa a grafia antiga (idéia, lingüística, heróico). A tradução segue o Acordo de 1990. A checagem no mod achou só um caso, "Heróico" em `ERA_CHAR_INFO_3040`, já incluído na lista de correções.

O PDF **não vai para o repositório** (não é necessário e pesa 4 MB). Ele é citado no guia.

## Roteiro depois dos 30 dias (jogo inteiro)

| Fase | Conteúdo | Tamanho | Estimativa |
|---|---|---|---|
| 2 | Descrições do jogo base (leis, traços, títulos) | 1.413 entradas, 27 mil palavras | 2 a 3 semanas |
| 3 | Eventos do jogo base (`text*`, `v*_`) | 15.137 entradas, 249 mil palavras | 3 a 4 meses |
| 4 | Interface das DLCs (Legacy of Rome → Holy Fury) | 12.553 entradas, 99 mil palavras | 1 a 2 meses |
| 5 | Descrições e eventos das DLCs (Holy Fury por último) | 17 mil entradas, 357 mil palavras | 4 a 6 meses |
| — | Nomes próprios (baronias, condados) | 23 mil entradas | Só os que têm forma consagrada em PT (Lisboa, Colônia) |

Para os eventos, os lotes devem ser menores (100 entradas) e extraídos por cadeia de eventos (`--prefixo EVTDESC`), para que o tom de cada história fique coerente.
