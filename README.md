[README.md](https://github.com/user-attachments/files/35914028/README.md)
<div align="center">

<img src="https://github.com/user-attachments/assets/819fd4f9-868b-43a2-8c1a-79cb6fc8414f" alt="Crusader Kings II — Tradução para o Português do Brasil" width="100%">

<br>

<a href="#sobre"><img src="https://github.com/user-attachments/assets/cf3e28b4-509e-40b7-948a-1523b54666a6" alt="Sobre" height="44"></a>
<a href="#como-funciona"><img src="https://github.com/user-attachments/assets/4ed1474f-ceea-42ab-8332-c998fab65dfd" alt="Como Funciona" height="44"></a>
<a href="#instalacao"><img src="https://github.com/user-attachments/assets/f5afff73-2c19-49b7-8653-1a2330244339" alt="Instalação" height="44"></a>
<a href="#progresso"><img src="https://github.com/user-attachments/assets/53d0f72a-fd90-418d-a87e-5307f1bb99d0" alt="Progresso" height="44"></a>
<a href="#planejamento"><img src="https://github.com/user-attachments/assets/13c7701a-620f-4016-8069-8b7cb5c39337" alt="Planejamento" height="44"></a>
<a href="#contribuir"><img src="https://github.com/user-attachments/assets/3d43f89b-aa75-4226-96e0-5475b46a1b84" alt="Contribuir" height="44"></a>

<br><br>

<img src="https://img.shields.io/badge/Crusader%20Kings%20II-3.3.3-7a1414?style=for-the-badge" alt="Versão do jogo 3.3.3">
<img src="https://img.shields.io/badge/idioma-PT--BR-c9982f?style=for-the-badge" alt="Idioma PT-BR">
<img src="https://img.shields.io/badge/status-em%20tradu%C3%A7%C3%A3o-5a2f1a?style=for-the-badge" alt="Status: em tradução">
<img src="https://img.shields.io/badge/traduzido-20,8%25-2e6b2e?style=for-the-badge" alt="Traduzido: 20,8%">

</div>

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="sobre"></a>

## ⚜️ Sobre o projeto

Este é um projeto pessoal com o objetivo de traduzir o **Crusader Kings II** para o português do Brasil, pouco a pouco.

Sou apenas um jogador casual e, infelizmente, não sei inglês. Por isso decidi começar esta tradução por conta própria, no meu próprio ritmo, para que eu também possa aproveitar o jogo no meu idioma.

O projeto ficará público e toda ajuda será muito bem-vinda! Caso encontre algum erro na tradução, tenha sugestões ou queira contribuir com correções, ficarei muito agradecido.

Se fizer alguma correção, peço que me marque para que eu possa acompanhar as alterações.

> **Meu objetivo é simples: conseguir jogar e aproveitar o Crusader Kings II em português!**

Toda contribuição é bem-vinda. Obrigado pelo apoio! ❤️

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="como-funciona"></a>

## 🕯️ Como o mod funciona

O Crusader Kings II não tem português oficial: os idiomas do jogo são inglês, francês, alemão e espanhol. Este mod **coloca o português no lugar do inglês**. Por isso o jogo continua em **English** nas opções, mas os textos aparecem em português.

**Por dentro:** todo texto do jogo (menus, botões, dicas, leis, eventos) fica em tabelas na pasta `localisation`. Cada linha tem um código e o texto em cada idioma:

```
STAT_WEALTH;Wealth;Richesses;Reichtum;;Riqueza;;;;;;;;;x      ← jogo original
STAT_WEALTH;Fortuna;Richesses;Reichtum;;Riqueza;;;;;;;;;x     ← mod (português na coluna do inglês)
```

O jogo lê os arquivos em ordem alfabética e usa a **primeira** versão que encontra de cada código. Os arquivos do mod começam com número (`00_`, `01_`…), então são lidos antes dos originais e a tradução vence.

**O que você precisa saber:**

- **Nada do jogo é alterado.** Os arquivos originais ficam intactos. Desativou o mod no launcher, o jogo volta ao inglês na hora.
- **A tradução é parcial e cresce aos poucos.** O que ainda não foi traduzido continua em inglês, então por enquanto o jogo fica misturado. Veja o [progresso](#progresso).
- **Deixe o idioma em English.** Em francês, alemão ou espanhol o jogo lê outras colunas e a tradução não aparece.
- **Só muda textos**, não regras nem balanceamento. Como acontece com qualquer mod no CK2, as conquistas da Steam podem não contar com ele ativo.

### Estrutura do mod

```
Projeto Traducao/
├── ProjetoTraducao.mod                 ← registro do mod no launcher ("Projeto Tradução")
└── ProjetoTraducao/
    ├── localisation/
    │   ├── 00_traducao_lotes.csv       ← todas as traduções novas juntas (é lido primeiro e vence)
    │   ├── 01_menus_e_configs.csv      ← base antiga: menus e configurações
    │   ├── 02_interface_geral.csv      ← base antiga: interface
    │   ├── 03_sociedade_e_geopolitica.csv
    │   ├── 04_sistemas_e_mescelanea.csv
    │   ├── 0_ui_lote001_alertas_guerra_e_diplomacia.csv
    │   └── 0_ui_lote002_interacoes_e_dicas.csv …  ← cópia de cada lote traduzido, com o assunto no nome
    ├── interface/                      ← tela inicial personalizada
    └── gfx/interface/                  ← imagens da tela inicial
```

O `00_traducao_lotes.csv` é gerado pelo script `montar_mod.py` a partir dos lotes em `trabalho/lotes/`.

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="instalacao"></a>

## 🛡️ Instalação

1. Baixe este repositório (botão verde **Code → Download ZIP**).
2. Copie a pasta `Projeto Traducao/ProjetoTraducao` e o arquivo `Projeto Traducao/ProjetoTraducao.mod` para:
   ```
   Documentos/Paradox Interactive/Crusader Kings II/mod/
   ```
3. Abra o launcher, ative o mod **Projeto Tradução - PT-BR (ver. 1.6.4)** e deixe o idioma do jogo em **English**. Desative outras traduções (por exemplo, a antiga "Projeto Korazon" ou a PTBRASIL), porque elas brigam pelos mesmos textos.

O mod substitui os textos em inglês pelo português, por isso o jogo continua em "English" nas opções.

> [!NOTE]
> Este repositório **não contém arquivos do jogo**. Crusader Kings II e seus textos originais pertencem à Paradox Interactive. Aqui ficam só a tradução, as ferramentas e a documentação.

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="progresso"></a>

## 📜 Progresso

<div align="center">

### Tradução geral: **20,8%**

`████░░░░░░░░░░░░░░░░`

<sub>17.568 de 84.450 textos · 16,1% das palavras · medido em 05/12/2026</sub>

</div>

| Parte do jogo | Progresso | Textos |
|---|---|---|
| 🏰 Interface do jogo base | `███████████████████░` **96,6%** | 14.628 de 15.137 |
| 📖 Eventos do jogo base | `░░░░░░░░░░░░░░░░░░░░` **2,1%** | 333 de 15.629 |
| 🛡️ Interface das DLCs | `███░░░░░░░░░░░░░░░░░` **15,7%** | 2.313 de 14.773 |
| 📜 Eventos das DLCs | `░░░░░░░░░░░░░░░░░░░░` **0%** | 2 de 15.379 |
| 🗺️ Nomes de lugares e títulos | `░░░░░░░░░░░░░░░░░░░░` **1,2%** | 293 de 23.532 |

A tradução começa pelo **jogo base**: primeiro a interface, depois as descrições e os eventos. As DLCs vêm depois, com Holy Fury por último. A base antiga do mod (palavras quebradas e chaves corrompidas) já foi corrigida.

Para medir o progresso atual (precisa do jogo na pasta `Crusader Kings II/`, ao lado):

```
python -I .claude/skills/ck2-traducao/scripts/progresso_ck2.py
```

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="planejamento"></a>

## 🗓️ Planejamento: próximos 6 meses

A tradução é feita **com IA e revisão humana**. Uma IA (Claude Code) faz o rascunho de cada lote seguindo um glossário e um guia de estilo. Um validador confere o formato, uma segunda revisão por IA aponta erros de sentido e de concordância, e por fim eu reviso e testo no jogo.

| Mês | Foco | Meta |
|---|---|---|
| **Dezembro/2026** | Interface do jogo base | De 47% a **100%**: menus, conselho, leis, guerra e tutorial sem inglês |
| **Janeiro/2027** | Descrições e títulos | Leis, traços, títulos, apelidos e nomes de reinos com forma consagrada |
| **Fevereiro/2027** | Eventos do jogo base (1/3) | Títulos, opções e os eventos de corte, conselho e família |
| **Março/2027** | Eventos do jogo base (2/3) | Eventos de guerra, intriga, religião e saúde |
| **Abril/2027** | Eventos do jogo base (3/3) e revisão | 🏆 **Versão 1.0: jogo base completo em português** |
| **Maio/2027** | Interface das DLCs | Legacy of Rome, Sword of Islam, The Old Gods, Republic e Sunset Invasion |

**Meta ao fim dos 6 meses:** jogo base completo, cerca de **45% dos textos e 50% das palavras** do jogo inteiro. Depois disso vêm as DLCs restantes, com Holy Fury por último (sozinha tem cerca de 228 mil palavras).

Detalhes no [plano de 6 meses](PLANO_6_MESES.md).

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<a id="contribuir"></a>

## ⚔️ Como contribuir

**Achou um erro jogando?** Abra uma [issue](https://github.com/Lukz009/Tradu-o-de-Crusader-Kings-2/issues) com o texto errado e, se puder, um print da tela. Já ajuda muito.

**Quer traduzir?**

1. Extraia um lote: `python -I .claude/skills/ck2-traducao/scripts/extrair_interface.py --qtd 400`
2. Traduza a coluna 2 no Notepad++, com a codificação em **ANSI**.
3. Valide: `python -I .claude/skills/ck2-traducao/scripts/validar_ck2.py trabalho/lotes/<lote>.csv`
4. Abra um pull request.

### Regras dos arquivos CSV

- Codificação **Windows-1252 (ANSI)** com quebra de linha CRLF. Nunca UTF-8.
- Nada de `;` dentro do texto: o jogo corta a frase ali.
- Variáveis `$X$`, comandos `[Root.GetName]` e cores `§Y…§!` exatamente como no inglês.
- Termos do jogo conforme o [glossário](.claude/skills/ck2-traducao/referencias/glossario.md) e o [guia de estilo](.claude/skills/ck2-traducao/referencias/estilo_portugues.md).

O `.gitattributes` marca os CSVs como `-text` para o Git não converter a codificação nem as quebras de linha.

### Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| `Projeto Traducao/ProjetoTraducao/` | O mod (textos em `localisation/*.csv`) |
| `trabalho/lotes/` | Lotes em tradução (rascunhos) |
| `trabalho/correcoes/` | Listas de correção geradas pelo validador |
| `.claude/skills/ck2-traducao/` | Regras, glossário, guia de estilo e scripts Python |
| `.claude/agents/` | Agentes de tradução e revisão para o Claude Code |
| `Crusader Kings II/` | **Não versionado.** Copie aqui a pasta do jogo para os scripts compararem com o inglês |

### Referências

- Guia de estilo baseado em *Língua Portuguesa e Literatura*, vários autores. Curitiba: SEED-PR, 2006 (livro didático público).
- Grafia conforme o Acordo Ortográfico de 1990.

<img src="https://github.com/user-attachments/assets/6cc0eba4-870e-420c-95ef-5be04de413b5" alt="" width="100%">

<div align="center">

<sub>Projeto de fã, sem ligação com a Paradox Interactive. Crusader Kings® é marca registrada da Paradox Interactive AB.</sub>

</div>
