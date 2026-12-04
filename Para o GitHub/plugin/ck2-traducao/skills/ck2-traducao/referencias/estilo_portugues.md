# Guia de português para a tradução do CK2

Regras tiradas do livro **Língua Portuguesa e Literatura** (Ensino Médio, SEED-PR, 2ª ed., 2006, livro didático público; reprodução autorizada com citação da fonte) e aplicadas aos textos do jogo. O livro trata mais de leitura, gêneros e discurso do que de gramática normativa. Os capítulos úteis estão indicados em cada seção.

> **Atenção à grafia.** O livro é de 2006, antes do Acordo Ortográfico de 1990 entrar em vigor (obrigatório desde 2016). Ele escreve "idéia", "lingüística", "cinqüenta", "heróico". **Na tradução use sempre a grafia atual**: ideia, linguística, cinquenta, heroico, assembleia, europeia, jiboia, voo, enjoo, creem, leem, para (verbo), pelo (substantivo). Mantêm acento: herói, papéis, anéis, céu, troféu, dói, constrói.

## 1. A vírgula muda o sentido (cap. 16, "Vírgulas e Significado")

O livro mostra que a posição da vírgula define a relação entre as palavras: "Só ele chorou" é diferente de "Só, ele chorou", e "Maria, nossa aluna, foi aprovada" é diferente de "Maria, nossa aluna foi aprovada" (no segundo, falamos *com* Maria).

No CK2:

- **Vocativo sempre entre vírgulas.** "Meu senhor, os rebeldes chegaram." / "Os rebeldes chegaram, meu senhor." Nunca "Meu senhor os rebeldes chegaram".
- **Aposto explicativo entre vírgulas**, dos dois lados: "[From.GetFirstName], seu irmão, exige o ducado." Esquecer a segunda vírgula transforma o aposto em vocativo.
- **Nunca vírgula entre sujeito e verbo**: ~~"O conselho do reino, decidiu"~~ → "O conselho do reino decidiu". O inglês às vezes tem vírgula ali por causa de uma oração intercalada; confira se ela ficou fechada.
- **Enumeração**: vírgula entre os itens e "e" antes do último, **sem** a vírgula de Oxford do inglês: "ouro, prestígio e piedade" (não "ouro, prestígio, e piedade").
- **Adjunto adverbial deslocado** longo pede vírgula: "Depois de anos de guerra, o reino finalmente se rendeu."
- **Lembrete do formato**: no CSV, `;` é proibido dentro do texto. Onde o inglês usa ponto e vírgula, use vírgula, ponto ou travessão, conforme o sentido (o cap. 16 lembra que a pontuação serve ao sentido, não à regra decorada).
- **Números decimais**: o livro lembra que o português usa vírgula decimal e o inglês, ponto. Isso vale para texto escrito por extenso. **Não mexa** em números gerados pelo jogo (`$VALUE$`, `[Root.GetWealth]`): eles saem como o motor formata.

## 2. Registro e variação linguística (cap. 13, "Variação Linguística", e cap. 12, "Linguagem Científica e Linguagem Cotidiana")

O livro defende que não existe uma forma "certa" para tudo: o registro deve ser **adequado** a quem fala, a quem ouve e à situação. Na tradução isso vira uma tabela de registros:

| Onde | Registro | Exemplo |
|---|---|---|
| Interface, tooltips, menus | Neutro, direto, claro, tratamento **você** | "Você não tem ouro suficiente." |
| Descrições de leis, títulos, mecânicas | Formal e técnico, impessoal | "Reduz a autoridade da coroa." |
| Narrador dos eventos (`EVTDESC`) | Literário, culto, sem ser arcaico | "A notícia chegou à corte ao amanhecer." |
| Falas de nobres e clérigos | Formal, tratamento de época | "Vossa Majestade", "meu senhor", "Vossa Santidade" |
| Falas de camponeses, soldados, bêbados | Pode ser coloquial, se o inglês for | "Ei, você aí!" |

- **Não transforme tudo em norma culta rígida.** Se o inglês é informal ("Bah!", "Fine, whatever."), a tradução também pode ser ("Ah, que seja.").
- **Pronomes de tratamento**: "Vossa Majestade" leva o verbo e os possessivos na **3ª pessoa** ("Vossa Majestade deseja…", "sua espada"), nunca "vossa espada" junto com "você".
- **Não misture tu e você** no mesmo texto. O padrão do mod é você. Use "vós" só se o evento for claramente cerimonial e mantenha a concordância (vós sois, vossos).

## 3. Linguagem jurídica e leis (cap. 2, "O Labirinto da Linguagem Jurídica")

O capítulo critica o texto jurídico truncado, cheio de termos arcaicos, que afasta o leitor. Para as leis do CK2 (sucessão, autoridade da coroa, leis de gênero):

- Prefira frases curtas e claras: "O herdeiro é escolhido por eleição." em vez de "Dar-se-á a escolha do herdeiro mediante eleição."
- Evite mesóclise e latinismos desnecessários ("dar-se-á", "outrossim", "destarte").
- Mantenha o termo técnico fixo do [glossário](glossario.md): o jogador precisa reconhecer a mesma lei em vários lugares.

## 4. Palavras com vários sentidos (cap. 14, "Múltiplas Significações", e cap. 6, "Palavras")

Muitas palavras do inglês do jogo têm sentido específico. Decida pelo contexto e registre no glossário:

- *Title*: título nobiliárquico, não "título do livro".
- *Court*: corte (do rei), não tribunal, salvo em eventos de julgamento.
- *Holding*: propriedade (⚠️ no glossário, ainda em decisão), nunca "segurando".
- *Claim*: reivindicação (ao título), conforme o glossário.
- *Liege*: suserano. *Vassal*: vassalo. *Realm*: reino (ou "domínios", quando confundir com *Kingdom*).
- Use `buscar_termo.py` antes de fixar um termo recorrente.

Evite também a ambiguidade que o inglês não tem: "Ele matou o irmão dele com a espada dele" fica melhor como "Ele matou o irmão com a própria espada".

## 5. Narrativa dos eventos (cap. 10, "Quem conta um conto")

- O narrador dos eventos fala com o jogador em 2ª pessoa ("Você descobre que…") quando o inglês usa *you*. Mantenha os tempos verbais coerentes dentro do evento (presente narrativo, se o inglês estiver no presente).
- Traduza a cena, não as palavras: o leitor deve sentir o mesmo tom (ironia, ameaça, humor). Expressões idiomáticas viram expressões equivalentes em PT.
- As opções (`EVTOPTA`, `EVTOPTB`…) são falas curtas do personagem. Mantenha curtas, na 1ª pessoa, com pontuação expressiva quando o inglês tiver ("Nunca!", "Que assim seja.").

## 6. Opinião e argumentação (cap. 9, "Estratégias de manifestar opinião")

Útil para textos de conselheiros e diplomacia (aceitar/recusar propostas): mantenha os conectivos que mostram a lógica do argumento (portanto, no entanto, além disso, já que). O inglês usa muito *however*/*but*; varie entre "mas", "porém", "no entanto" sem trocar o sentido.

## Checklist rápido de revisão

1. Grafia pós-Acordo (sem "idéia", "heróico", trema).
2. Vírgula: vocativo e aposto fechados, nenhuma entre sujeito e verbo, sem vírgula de Oxford.
3. Registro adequado a quem fala (tabela da seção 2).
4. Tratamento coerente: você **ou** Vossa Majestade com 3ª pessoa, sem misturar.
5. Termos do glossário.
6. Nada de `;`, variáveis e cores iguais ao inglês (isso o `validar_ck2.py` confere).
