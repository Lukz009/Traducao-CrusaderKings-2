# Plano de 6 meses: tradução PT-BR do Crusader Kings II

**Período:** dezembro de 2026 a maio de 2027
**Como a tradução é feita:** com IA (Claude Code) e revisão humana. O agente `tradutor-ck2` faz o rascunho de cada lote seguindo o glossário e o guia de estilo, o `validar_ck2.py` confere o formato, o agente `revisor-ck2` aponta erros de sentido e de concordância, e o autor revisa e testa no jogo.

**Meta dos 6 meses:** o **jogo base inteiro em português** (interface, descrições e eventos), com a interface das principais DLCs começada. As DLCs grandes (Holy Fury, Monks and Mystics, Reaper's Due) ficam para depois.

## Onde estamos (medido em 03/12/2026)

| Parte | Traduzido | Palavras |
|---|---|---|
| **Geral** | 8.084 de 84.450 entradas (**9,6%**) | 6,0% |
| Interface do jogo base | 7.081 de 15.137 (**46,8%**) | 43,1% |
| Eventos do jogo base | 333 de 15.629 (2,1%) | 1,4% |
| Interface das DLCs | 378 de 14.773 (2,6%) | 2,0% |
| Eventos das DLCs | 2 de 15.379 (0%) | 0% |
| Nomes de lugares e títulos | 290 de 23.532 (1,2%) | 1,9% |

Lotes prontos: `0_ui_lote001` a `013`, `0_text1_00001-00050` e `0_text8_lote001`. Os lotes `014` e `015` já foram extraídos e aguardam tradução.

## Ritmo previsto

- Um lote de interface tem 400 entradas (2 a 3,5 mil palavras). Com rascunho por IA, validação e revisão, dá para fechar **3 lotes por sessão**.
- Eventos são texto narrativo: rendem menos, cerca de **15 a 20 mil palavras por semana** com revisão cuidadosa.

## Mês a mês

| Mês | Foco | Meta | Pronto quando |
|---|---|---|---|
| **1. Dezembro/2026** | Terminar a interface do jogo base | Interface base: 47% → **100%** (cerca de 20 lotes) | Menus, conselho, leis, guerra, diplomacia e tutorial sem inglês. Teste de uma partida completa |
| **2. Janeiro/2027** | Descrições e títulos | Leis, traços, títulos, apelidos e modificadores do jogo base. Nomes de impérios e reinos com forma consagrada (França, Aquitânia, Castela) | Telas de personagem e de título 100% em português. Duplicatas antigas do mod limpas |
| **3. Fevereiro/2027** | Eventos do jogo base, parte 1 | Títulos e opções dos eventos (curtos) e as primeiras 90 mil palavras de descrições | Eventos comuns da corte, do conselho e da família em português |
| **4. Março/2027** | Eventos do jogo base, parte 2 | Mais 90 mil palavras | Eventos de guerra, intriga, religião e saúde |
| **5. Abril/2027** | Eventos do jogo base, parte 3 e revisão | Últimas 85 mil palavras. Revisão geral jogando | **Versão 1.0: jogo base completo em português** |
| **6. Maio/2027** | Interface das DLCs | Interface de Legacy of Rome, Sword of Islam, The Old Gods, Republic e Sunset Invasion | Mecânicas dessas DLCs com menus em português |

**Ao fim dos 6 meses**, a previsão é ter cerca de **45% das entradas e 50% das palavras** do jogo traduzidas, com o jogo base completo.

## Depois dos 6 meses

1. Interface das DLCs restantes (Monks and Mystics, Jade Dragon, Rajas of India, Reaper's Due).
2. Eventos das DLCs, com Holy Fury por último (sozinho tem cerca de 228 mil palavras).
3. Nomes de baronias, condados e ducados só onde houver forma consagrada em português. Os demais ficam como no original.

## Como acompanhar

```
python -I .claude/skills/ck2-traducao/scripts/progresso_ck2.py
```

A cada leva de lotes: atualizar a tabela "Onde estamos" deste arquivo e a aba **Progresso** do [README](README.md).
