# Correções obrigatórias (ERROS) — 03/12/2026

Gerado por `validar_ck2.py`. Estes itens quebram ou aparecem errados no jogo.
Corrija à mão no Notepad++ (codificação **ANSI / Windows-1252**) e rode o validador de novo.
Ordem sugerida: chaves corrompidas → `;` interno → palavras quebradas (gree, Como) → acentos corrompidos → duplicatas.

Mais um item achado pela checagem de grafia (Acordo Ortográfico de 1990):
- `03_sociedade_e_geopolitica.csv:81` **ERA_CHAR_INFO_3040** — "Heróico" → **"Heroico"** (sem acento desde o Acordo)

## [ERRO] Chave duplicada com textos DIFERENTES (o jogo usa só a primeira) — 108

- `00_traducao_lotes.csv:447` **alan** — 00_traducao_lotes.csv:447 | 03_sociedade_e_geopolitica.csv:564  → vale 00_traducao_lotes.csv:447
- `00_traducao_lotes.csv:448` **pecheneg** — 00_traducao_lotes.csv:448 | 03_sociedade_e_geopolitica.csv:579  → vale 00_traducao_lotes.csv:448
- `00_traducao_lotes.csv:486` **DYNATREE_EXPAND** — 00_traducao_lotes.csv:486 | 02_interface_geral.csv:1795  → vale 00_traducao_lotes.csv:486
- `00_traducao_lotes.csv:691` **FE_BOOKEDMARKED** — 00_traducao_lotes.csv:691 | 01_menus_e_configs.csv:20  → vale 00_traducao_lotes.csv:691
- `00_traducao_lotes.csv:1166` **city_contract_3** — 00_traducao_lotes.csv:1166 | 02_interface_geral.csv:171  → vale 00_traducao_lotes.csv:1166
- `00_traducao_lotes.csv:1430` **claimant_vs_holder** — 00_traducao_lotes.csv:1430 | 02_interface_geral.csv:531  → vale 00_traducao_lotes.csv:1430
- `00_traducao_lotes.csv:2245` **SM_GAMMA** — 00_traducao_lotes.csv:2245 | 01_menus_e_configs.csv:109  → vale 00_traducao_lotes.csv:2245
- `00_traducao_lotes.csv:2989` **PLOT** — 00_traducao_lotes.csv:2989 | 02_interface_geral.csv:1130  → vale 00_traducao_lotes.csv:2989
- `00_traducao_lotes.csv:3040` **nick_the_ironside** — 00_traducao_lotes.csv:3040 | 04_sistemas_e_mescelanea.csv:8990  → vale 00_traducao_lotes.csv:3040
- `00_traducao_lotes.csv:3070` **REL_WARD** — 00_traducao_lotes.csv:3070 | 02_interface_geral.csv:1378  → vale 00_traducao_lotes.csv:3070
- `00_traducao_lotes.csv:3105` **PLOT_BACKERS** — 00_traducao_lotes.csv:3105 | 02_interface_geral.csv:1128  → vale 00_traducao_lotes.csv:3105
- `00_traducao_lotes.csv:3107` **PLOTS_PLOT** — 00_traducao_lotes.csv:3107 | 02_interface_geral.csv:1131  → vale 00_traducao_lotes.csv:3107
- `00_traducao_lotes.csv:3108` **PLOTS_TARGET** — 00_traducao_lotes.csv:3108 | 02_interface_geral.csv:1132  → vale 00_traducao_lotes.csv:3108
- `00_traducao_lotes.csv:3109` **PLOTS_BACKERS** — 00_traducao_lotes.csv:3109 | 02_interface_geral.csv:1129  → vale 00_traducao_lotes.csv:3109
- `00_traducao_lotes.csv:3220` **CHAR_SETTLEMENTS** — 00_traducao_lotes.csv:3220 | 02_interface_geral.csv:1804  → vale 00_traducao_lotes.csv:3220
- `01_menus_e_configs.csv:316` **LOADING_TIP_0** — 01_menus_e_configs.csv:316 | 01_menus_e_configs.csv:326  → vale 01_menus_e_configs.csv:316
- `01_menus_e_configs.csv:319` **LOADING_TIP_15** — 01_menus_e_configs.csv:319 | 01_menus_e_configs.csv:339  → vale 01_menus_e_configs.csv:319
- `01_menus_e_configs.csv:321` **LOADING_TIP_21** — 01_menus_e_configs.csv:321 | 01_menus_e_configs.csv:344  → vale 01_menus_e_configs.csv:321
- `01_menus_e_configs.csv:322` **LOADING_TIP_16** — 01_menus_e_configs.csv:322 | 01_menus_e_configs.csv:340  → vale 01_menus_e_configs.csv:322
- `01_menus_e_configs.csv:323` **LOADING_TIP_17** — 01_menus_e_configs.csv:323 | 01_menus_e_configs.csv:341  → vale 01_menus_e_configs.csv:323
- `01_menus_e_configs.csv:324` **LOADING_TIP_18** — 01_menus_e_configs.csv:324 | 01_menus_e_configs.csv:342  → vale 01_menus_e_configs.csv:324
- `01_menus_e_configs.csv:325` **LOADING_TIP_20** — 01_menus_e_configs.csv:325 | 01_menus_e_configs.csv:343  → vale 01_menus_e_configs.csv:325
- `01_menus_e_configs.csv:408` **MATCHMAKING_SERVERS_SEARCHING** — 01_menus_e_configs.csv:408 | 01_menus_e_configs.csv:435  → vale 01_menus_e_configs.csv:408
- `02_interface_geral.csv:18` **STAT_DEMESNE_SIZE** — 02_interface_geral.csv:18 | 02_interface_geral.csv:20 | 04_sistemas_e_mescelanea.csv:6  → vale 02_interface_geral.csv:18
- `02_interface_geral.csv:49` **MAPMODE_DUCHIES_DESC** — 02_interface_geral.csv:49 | 02_interface_geral.csv:73  → vale 02_interface_geral.csv:49
- `02_interface_geral.csv:51` **MAPMODE_KINGDOMS_DESC** — 02_interface_geral.csv:51 | 02_interface_geral.csv:74  → vale 02_interface_geral.csv:51
- `02_interface_geral.csv:132` **REL_LIEGE** — 02_interface_geral.csv:132 | 02_interface_geral.csv:1379  → vale 02_interface_geral.csv:132
- `02_interface_geral.csv:159` **city_kingdom_of** — 02_interface_geral.csv:159 | 03_sociedade_e_geopolitica.csv:198  → vale 02_interface_geral.csv:159
- `02_interface_geral.csv:161` **city_county_of** — 02_interface_geral.csv:161 | 03_sociedade_e_geopolitica.csv:200  → vale 02_interface_geral.csv:161
- `02_interface_geral.csv:237` **crown_authority_1** — 02_interface_geral.csv:237 | 02_interface_geral.csv:519  → vale 02_interface_geral.csv:237
- `02_interface_geral.csv:254` **investiture_law_1** — 02_interface_geral.csv:254 | 02_interface_geral.csv:521  → vale 02_interface_geral.csv:254
- `02_interface_geral.csv:283` **temple_county_of_christian** — 02_interface_geral.csv:283 | 03_sociedade_e_geopolitica.csv:211  → vale 02_interface_geral.csv:283
- `02_interface_geral.csv:284` **temple_county_of_muslim** — 02_interface_geral.csv:284 | 03_sociedade_e_geopolitica.csv:212  → vale 02_interface_geral.csv:284
- `02_interface_geral.csv:320` **cynical** — 02_interface_geral.csv:320 | 03_sociedade_e_geopolitica.csv:390  → vale 02_interface_geral.csv:320
- `02_interface_geral.csv:358` **alert_available_minor_title_instant** — 02_interface_geral.csv:358 | 02_interface_geral.csv:541  → vale 02_interface_geral.csv:358
- `02_interface_geral.csv:374` **title_high_almoner** — 02_interface_geral.csv:374 | 02_interface_geral.csv:1640  → vale 02_interface_geral.csv:374
- `02_interface_geral.csv:445` **DIPLOMATIC_ACTION** — 02_interface_geral.csv:445 | 02_interface_geral.csv:1735  → vale 02_interface_geral.csv:445
- `02_interface_geral.csv:474` **MAX_SIZE_FORMULA** — 02_interface_geral.csv:474 | 02_interface_geral.csv:483 | 04_sistemas_e_mescelanea.csv:13  → vale 02_interface_geral.csv:474
- `02_interface_geral.csv:479` **GAVELKIND_DEMESNE_BONUS** — 02_interface_geral.csv:479 | 04_sistemas_e_mescelanea.csv:23  → vale 02_interface_geral.csv:479
- `02_interface_geral.csv:498` **TECH_NOBLE_CUSTOMS_DESC** — 02_interface_geral.csv:498 | 02_interface_geral.csv:845  → vale 02_interface_geral.csv:498
- `02_interface_geral.csv:499` **TECH_POPULAR_CUSTOMS_DESC** — 02_interface_geral.csv:499 | 02_interface_geral.csv:847  → vale 02_interface_geral.csv:499
- `02_interface_geral.csv:500` **TECH_RELIGIOUS_CUSTOMS_DESC** — 02_interface_geral.csv:500 | 02_interface_geral.csv:849  → vale 02_interface_geral.csv:500
- `02_interface_geral.csv:520` **faction_succ_gavelkind_short** — 02_interface_geral.csv:520 | 04_sistemas_e_mescelanea.csv:22  → vale 02_interface_geral.csv:520
- `02_interface_geral.csv:528` **CHAR_BOTH** — 02_interface_geral.csv:528 | 04_sistemas_e_mescelanea.csv:24  → vale 02_interface_geral.csv:528
- `02_interface_geral.csv:532` **opinion_realm_foreign_culture** — 02_interface_geral.csv:532 | 02_interface_geral.csv:537 | 04_sistemas_e_mescelanea.csv:18  → vale 02_interface_geral.csv:532
- `02_interface_geral.csv:533` **opinion_realm_related_culture** — 02_interface_geral.csv:533 | 04_sistemas_e_mescelanea.csv:19  → vale 02_interface_geral.csv:533
- `02_interface_geral.csv:535` **VASSAL_OPINION_CHANGE** — 02_interface_geral.csv:535 | 02_interface_geral.csv:536  → vale 02_interface_geral.csv:535
- `02_interface_geral.csv:572` **title_cupbearer** — 02_interface_geral.csv:572 | 02_interface_geral.csv:1641  → vale 02_interface_geral.csv:572
- `02_interface_geral.csv:582` **b_liege** — 02_interface_geral.csv:582 | 04_sistemas_e_mescelanea.csv:1275  → vale 02_interface_geral.csv:582
- `02_interface_geral.csv:586` **GetRelation_Liege** — 02_interface_geral.csv:586 | 02_interface_geral.csv:1306  → vale 02_interface_geral.csv:586
- `02_interface_geral.csv:758` **MIL_RANK** — 02_interface_geral.csv:758 | 02_interface_geral.csv:1429  → vale 02_interface_geral.csv:758
- `02_interface_geral.csv:916` **employ_stewardess** — 02_interface_geral.csv:916 | 02_interface_geral.csv:1125  → vale 02_interface_geral.csv:916
- `02_interface_geral.csv:917` **employ_stewardess_desc** — 02_interface_geral.csv:917 | 02_interface_geral.csv:1126  → vale 02_interface_geral.csv:917
- `02_interface_geral.csv:955` **PLOT_TARGET** — 02_interface_geral.csv:955 | 02_interface_geral.csv:1133  → vale 02_interface_geral.csv:955
- `02_interface_geral.csv:1182` **DYNA_CHILDREN** — 02_interface_geral.csv:1182 | 03_sociedade_e_geopolitica.csv:482  → vale 02_interface_geral.csv:1182
- `02_interface_geral.csv:1324` **WONDERS_INTERFACE_LABEL** — 02_interface_geral.csv:1324 | 02_interface_geral.csv:1733 | 03_sociedade_e_geopolitica.csv:517 | 03_sociedade_e_geopolitica.csv:528  → vale 02_interface_geral.csv:1324
- `02_interface_geral.csv:1330` **FAM_CHILDREN** — 02_interface_geral.csv:1330 | 03_sociedade_e_geopolitica.csv:491  → vale 02_interface_geral.csv:1330
- `02_interface_geral.csv:1493` **OFFER_MARRIGE_INTERACTION_TITLE** — 02_interface_geral.csv:1493 | 03_sociedade_e_geopolitica.csv:432  → vale 02_interface_geral.csv:1493
- `02_interface_geral.csv:1586` **RULES_ACHIEVEMENT_REQUIRE_RULES** — 02_interface_geral.csv:1586 | 02_interface_geral.csv:1589  → vale 02_interface_geral.csv:1586
- `02_interface_geral.csv:1690` **CIW_GOTOLOCATION_DEL** — 02_interface_geral.csv:1690 | 03_sociedade_e_geopolitica.csv:622  → vale 02_interface_geral.csv:1690
- `02_interface_geral.csv:1697` **CH_BORN** — 02_interface_geral.csv:1697 | 03_sociedade_e_geopolitica.csv:614  → vale 02_interface_geral.csv:1697
- `03_sociedade_e_geopolitica.csv:232` **proud** — 03_sociedade_e_geopolitica.csv:232 | 04_sistemas_e_mescelanea.csv:33  → vale 03_sociedade_e_geopolitica.csv:232
- `03_sociedade_e_geopolitica.csv:234` **humble** — 03_sociedade_e_geopolitica.csv:234 | 04_sistemas_e_mescelanea.csv:29  → vale 03_sociedade_e_geopolitica.csv:234
- `03_sociedade_e_geopolitica.csv:376` **envious** — 03_sociedade_e_geopolitica.csv:376 | 04_sistemas_e_mescelanea.csv:26  → vale 03_sociedade_e_geopolitica.csv:376
- `03_sociedade_e_geopolitica.csv:417` **ABROAD_TAB_IRO** — 03_sociedade_e_geopolitica.csv:417 | 03_sociedade_e_geopolitica.csv:504  → vale 03_sociedade_e_geopolitica.csv:417
- `03_sociedade_e_geopolitica.csv:623` **k_almohad** — 03_sociedade_e_geopolitica.csv:623 | 04_sistemas_e_mescelanea.csv:8807  → vale 03_sociedade_e_geopolitica.csv:623
- `03_sociedade_e_geopolitica.csv:624` **k_almohad_adj** — 03_sociedade_e_geopolitica.csv:624 | 04_sistemas_e_mescelanea.csv:8808  → vale 03_sociedade_e_geopolitica.csv:624
- `03_sociedade_e_geopolitica.csv:625` **k_al-murabitids** — 03_sociedade_e_geopolitica.csv:625 | 04_sistemas_e_mescelanea.csv:8809  → vale 03_sociedade_e_geopolitica.csv:625
- `03_sociedade_e_geopolitica.csv:626` **k_al-murabitids_adj** — 03_sociedade_e_geopolitica.csv:626 | 04_sistemas_e_mescelanea.csv:8810  → vale 03_sociedade_e_geopolitica.csv:626
- `03_sociedade_e_geopolitica.csv:628` **k_cyprus** — 03_sociedade_e_geopolitica.csv:628 | 04_sistemas_e_mescelanea.csv:8812  → vale 03_sociedade_e_geopolitica.csv:628
- `03_sociedade_e_geopolitica.csv:629` **k_cyprus_adj** — 03_sociedade_e_geopolitica.csv:629 | 04_sistemas_e_mescelanea.csv:8813  → vale 03_sociedade_e_geopolitica.csv:629
- `03_sociedade_e_geopolitica.csv:635` **k_cuman_adj** — 03_sociedade_e_geopolitica.csv:635 | 04_sistemas_e_mescelanea.csv:8819  → vale 03_sociedade_e_geopolitica.csv:635
- `03_sociedade_e_geopolitica.csv:636` **k_eretnid** — 03_sociedade_e_geopolitica.csv:636 | 04_sistemas_e_mescelanea.csv:8820  → vale 03_sociedade_e_geopolitica.csv:636
- `03_sociedade_e_geopolitica.csv:637` **k_fatimids** — 03_sociedade_e_geopolitica.csv:637 | 04_sistemas_e_mescelanea.csv:8821  → vale 03_sociedade_e_geopolitica.csv:637
- `03_sociedade_e_geopolitica.csv:638` **k_fatimids_adj** — 03_sociedade_e_geopolitica.csv:638 | 04_sistemas_e_mescelanea.csv:8822  → vale 03_sociedade_e_geopolitica.csv:638
- `03_sociedade_e_geopolitica.csv:640` **e_golden_horde** — 03_sociedade_e_geopolitica.csv:640 | 04_sistemas_e_mescelanea.csv:8824  → vale 03_sociedade_e_geopolitica.csv:640
- `03_sociedade_e_geopolitica.csv:642` **k_hammadid** — 03_sociedade_e_geopolitica.csv:642 | 04_sistemas_e_mescelanea.csv:8826  → vale 03_sociedade_e_geopolitica.csv:642
- `03_sociedade_e_geopolitica.csv:643` **e_il-khanate** — 03_sociedade_e_geopolitica.csv:643 | 04_sistemas_e_mescelanea.csv:8827  → vale 03_sociedade_e_geopolitica.csv:643
- `03_sociedade_e_geopolitica.csv:647` **k_marinid** — 03_sociedade_e_geopolitica.csv:647 | 04_sistemas_e_mescelanea.csv:8831  → vale 03_sociedade_e_geopolitica.csv:647
- `03_sociedade_e_geopolitica.csv:649` **k_naples** — 03_sociedade_e_geopolitica.csv:649 | 04_sistemas_e_mescelanea.csv:8833  → vale 03_sociedade_e_geopolitica.csv:649
- `03_sociedade_e_geopolitica.csv:650` **k_naples_adj** — 03_sociedade_e_geopolitica.csv:650 | 04_sistemas_e_mescelanea.csv:8834  → vale 03_sociedade_e_geopolitica.csv:650
- `03_sociedade_e_geopolitica.csv:652` **k_navarra_adj** — 03_sociedade_e_geopolitica.csv:652 | 04_sistemas_e_mescelanea.csv:8836  → vale 03_sociedade_e_geopolitica.csv:652
- `03_sociedade_e_geopolitica.csv:653` **k_bosnia** — 03_sociedade_e_geopolitica.csv:653 | 04_sistemas_e_mescelanea.csv:8837  → vale 03_sociedade_e_geopolitica.csv:653
- `03_sociedade_e_geopolitica.csv:654` **k_bosnia_adj** — 03_sociedade_e_geopolitica.csv:654 | 04_sistemas_e_mescelanea.csv:8838  → vale 03_sociedade_e_geopolitica.csv:654
- `03_sociedade_e_geopolitica.csv:655` **k_nubia** — 03_sociedade_e_geopolitica.csv:655 | 04_sistemas_e_mescelanea.csv:8839  → vale 03_sociedade_e_geopolitica.csv:655
- `03_sociedade_e_geopolitica.csv:656` **k_nubia_adj** — 03_sociedade_e_geopolitica.csv:656 | 04_sistemas_e_mescelanea.csv:8840  → vale 03_sociedade_e_geopolitica.csv:656
- `03_sociedade_e_geopolitica.csv:657` **k_ottoman** — 03_sociedade_e_geopolitica.csv:657 | 04_sistemas_e_mescelanea.csv:8841  → vale 03_sociedade_e_geopolitica.csv:657
- `03_sociedade_e_geopolitica.csv:658` **k_ottoman_adj** — 03_sociedade_e_geopolitica.csv:658 | 04_sistemas_e_mescelanea.csv:8842  → vale 03_sociedade_e_geopolitica.csv:658
- `03_sociedade_e_geopolitica.csv:660` **k_rum_adj** — 03_sociedade_e_geopolitica.csv:660 | 04_sistemas_e_mescelanea.csv:8844  → vale 03_sociedade_e_geopolitica.csv:660
- `03_sociedade_e_geopolitica.csv:663` **k_spanish_galicia** — 03_sociedade_e_geopolitica.csv:663 | 04_sistemas_e_mescelanea.csv:8847  → vale 03_sociedade_e_geopolitica.csv:663
- `03_sociedade_e_geopolitica.csv:664` **k_spanish_galicia_adj** — 03_sociedade_e_geopolitica.csv:664 | 04_sistemas_e_mescelanea.csv:8848  → vale 03_sociedade_e_geopolitica.csv:664
- `03_sociedade_e_geopolitica.csv:666` **k_trebizond** — 03_sociedade_e_geopolitica.csv:666 | 04_sistemas_e_mescelanea.csv:8850  → vale 03_sociedade_e_geopolitica.csv:666
- `03_sociedade_e_geopolitica.csv:667` **k_trebizond_adj** — 03_sociedade_e_geopolitica.csv:667 | 04_sistemas_e_mescelanea.csv:8851  → vale 03_sociedade_e_geopolitica.csv:667
- `03_sociedade_e_geopolitica.csv:669` **k_trinacria_adj** — 03_sociedade_e_geopolitica.csv:669 | 04_sistemas_e_mescelanea.csv:8853  → vale 03_sociedade_e_geopolitica.csv:669
- `03_sociedade_e_geopolitica.csv:670` **k_venice** — 03_sociedade_e_geopolitica.csv:670 | 04_sistemas_e_mescelanea.csv:8854  → vale 03_sociedade_e_geopolitica.csv:670
- `03_sociedade_e_geopolitica.csv:671` **k_venice_adj** — 03_sociedade_e_geopolitica.csv:671 | 04_sistemas_e_mescelanea.csv:8855  → vale 03_sociedade_e_geopolitica.csv:671
- `03_sociedade_e_geopolitica.csv:673` **k_zenata_adj** — 03_sociedade_e_geopolitica.csv:673 | 04_sistemas_e_mescelanea.csv:8857  → vale 03_sociedade_e_geopolitica.csv:673
- `03_sociedade_e_geopolitica.csv:674` **k_zirid** — 03_sociedade_e_geopolitica.csv:674 | 04_sistemas_e_mescelanea.csv:8858  → vale 03_sociedade_e_geopolitica.csv:674
- `03_sociedade_e_geopolitica.csv:675` **k_ziyanids** — 03_sociedade_e_geopolitica.csv:675 | 04_sistemas_e_mescelanea.csv:8859  → vale 03_sociedade_e_geopolitica.csv:675
- `03_sociedade_e_geopolitica.csv:676` **k_ziyanids_adj** — 03_sociedade_e_geopolitica.csv:676 | 04_sistemas_e_mescelanea.csv:8860  → vale 03_sociedade_e_geopolitica.csv:676
- `03_sociedade_e_geopolitica.csv:677` **k_seljuk_turks_adj** — 03_sociedade_e_geopolitica.csv:677 | 04_sistemas_e_mescelanea.csv:8861  → vale 03_sociedade_e_geopolitica.csv:677
- `03_sociedade_e_geopolitica.csv:678` **k_papal_state** — 03_sociedade_e_geopolitica.csv:678 | 04_sistemas_e_mescelanea.csv:8862  → vale 03_sociedade_e_geopolitica.csv:678
- `03_sociedade_e_geopolitica.csv:680` **k_orthodox** — 03_sociedade_e_geopolitica.csv:680 | 04_sistemas_e_mescelanea.csv:8864  → vale 03_sociedade_e_geopolitica.csv:680
- `03_sociedade_e_geopolitica.csv:681` **k_orthodox_adj** — 03_sociedade_e_geopolitica.csv:681 | 04_sistemas_e_mescelanea.csv:8865  → vale 03_sociedade_e_geopolitica.csv:681
- `04_sistemas_e_mescelanea.csv:64` **String_November** — 04_sistemas_e_mescelanea.csv:64 | 04_sistemas_e_mescelanea.csv:132  → vale 04_sistemas_e_mescelanea.csv:64
- `04_sistemas_e_mescelanea.csv:65` **String_December** — 04_sistemas_e_mescelanea.csv:65 | 04_sistemas_e_mescelanea.csv:133  → vale 04_sistemas_e_mescelanea.csv:65
- `04_sistemas_e_mescelanea.csv:99` **string_steppe** — 04_sistemas_e_mescelanea.csv:99 | 04_sistemas_e_mescelanea.csv:111  → vale 04_sistemas_e_mescelanea.csv:99
- `04_sistemas_e_mescelanea.csv:100` **string_desert** — 04_sistemas_e_mescelanea.csv:100 | 04_sistemas_e_mescelanea.csv:108  → vale 04_sistemas_e_mescelanea.csv:100

## [ERRO] Chave não existe no jogo — provavelmente corrompida (a linha não tem efeito) — 42

- `02_interface_geral.csv:375` **itle_cupbearer** — original: title_cupbearer
- `02_interface_geral.csv:379` **title_commeer** — original: title_commander
- `02_interface_geral.csv:380` **title_commeer_desc** — original: title_commander_desc
- `02_interface_geral.csv:543` **SHOW_COMMeERS_ONLY** — original: SHOW_COMMANDERS_ONLY
- `02_interface_geral.csv:544` **AUTO_ASSIGN_COMMeERS** — original: AUTO_ASSIGN_COMMANDERS
- `02_interface_geral.csv:553` **CeIDATE_OPINION** — original: CANDIDATE_OPINION
- `02_interface_geral.csv:571` **NO_CeIDATES** — original: NO_CANDIDATES
- `02_interface_geral.csv:578` **e_TRIGGER_STARTS** — original: AND_TRIGGER_STARTS
- `02_interface_geral.csv:579` **Ne_TRIGGER_STARTS** — original: NAND_TRIGGER_STARTS
- `02_interface_geral.csv:924` **hold_gre_hunt** — original: hold_grand_hunt
- `02_interface_geral.csv:925` **hold_gre_hunt_desc** — original: hold_grand_hunt_desc
- `02_interface_geral.csv:941` **NAMED_CHARACTER_CREATED_FEMALE** — original: NAMED_CHARACTER_CREATED
- `02_interface_geral.csv:1098` **JORMUNGeR** — original: JORMUNGANDR
- `02_interface_geral.csv:1172` **DYNATREE_CasaOF** — original: DYNATREE_HOUSEOF
- `02_interface_geral.csv:1179` **DYNATREE_EXPe** — original: DYNATREE_EXPAND
- `02_interface_geral.csv:1185` **DYNA_GRePARENTS** — original: DYNA_GRANDPARENTS
- `02_interface_geral.csv:1186` **DYNA_GREATGRePARENTS** — original: DYNA_GREATGRANDPARENTS
- `02_interface_geral.csv:1192` **DYNA_F_ONLYLeED** — original: DYNA_F_ONLYLANDED
- `02_interface_geral.csv:1193` **DYNA_F_ONLYLeED_TT** — original: DYNA_F_ONLYLANDED_TT
- `02_interface_geral.csv:1207` **e** — original: AND
- `02_interface_geral.csv:1237` **opinion_breed_heretic** — original: opinion_branded_heretic
- `02_interface_geral.csv:1276` **RELATIONAL_CHAR_FAMILY_REL_FEMALE** — original: RELATIONAL_CHAR_FAMILY_REL
- `02_interface_geral.csv:1277` **GetRelation_Husbe** — original: GetRelation_Husband
- `02_interface_geral.csv:1279` **GetRelation_FatherHusbe** — original: GetRelation_FatherHusband
- `02_interface_geral.csv:1281` **GetRelation_SonHusbe** — original: GetRelation_SonHusband
- `02_interface_geral.csv:1283` **GetRelation_BrotherHusbe** — original: GetRelation_BrotherHusband
- `02_interface_geral.csv:1286` **GetRelation_Gremother** — original: GetRelation_Grandmother
- `02_interface_geral.csv:1287` **GetRelation_Grefather** — original: GetRelation_Grandfather
- `02_interface_geral.csv:1290` **GetRelation_Gredaughter** — original: GetRelation_Granddaughter
- `02_interface_geral.csv:1291` **GetRelation_Greson** — original: GetRelation_Grandson
- `02_interface_geral.csv:1364` **REL_HUSBe** — original: REL_HUSBAND
- `02_interface_geral.csv:1391` **GOV_ADDITIONAL_COMMeERS_DESC** — original: GOV_ADDITIONAL_COMMANDERS_DESC
- `02_interface_geral.csv:1392` **GOV_FEWER_COMMeERS_DESC** — original: GOV_FEWER_COMMANDERS_DESC
- `02_interface_geral.csv:1444` **tring_ambition** — original: String_ambition
- `03_sociedade_e_geopolitica.csv:682` **k_seljuk_turks** — original: e_seljuk_turks
- `04_sistemas_e_mescelanea.csv:1` **TAT_WEALTH** — original: STAT_WEALTH
- `04_sistemas_e_mescelanea.csv:81` **tring_plains** — original: string_plains
- `04_sistemas_e_mescelanea.csv:9027` **nick_the_young_female** — original: nick_the_young_eagle
- `04_sistemas_e_mescelanea.csv:9074` **nick_the_magnificent_female** — original: nick_the_magnificent
- `04_sistemas_e_mescelanea.csv:9089` **nick_the_magnanimous_female** — original: nick_the_magnanimous
- `04_sistemas_e_mescelanea.csv:9097` **nick_the_great_female** — original: nick_the_great_eagle
- `04_sistemas_e_mescelanea.csv:9100` **nick_the_ill_tempered_female** — original: nick_the_ill_tempered

## [ERRO] palavra colada a "Como" (substituição "as a"→"Como") — 27

- `00_traducao_lotes.csv:259` **GIFT_SCREEN1_TEXT** — sco há mais de um mês!\n\nComo agradecimento, prep
- `00_traducao_lotes.csv:263` **GIFT_SCREEN2_TEXT** — há mais de dois meses!\n\nComo agradecimento, prep
- `02_interface_geral.csv:11` **STAT_DEMESNE_SIZE_DESC** — eu domínio consiste em todComos suas propriedades 
- `02_interface_geral.csv:80` **MAPMODE_TRADE_ZONES_DESC** — TodComos Zonas Comerciais, 
- `02_interface_geral.csv:174` **city_tax_desc** — e ouro de qualquer país, mComo sua tributação pode
- `02_interface_geral.csv:191` **feudal_contract_0_desc** — devem fornecer a você apenComo maioria de suas tro
- `02_interface_geral.csv:213` **tribal_contract_desc** — as tribos de fornecer tropComoo seu suserano.
- `02_interface_geral.csv:223` **tribal_tax_desc** — os não geram muito ouro, mComo tributação delas po
- `02_interface_geral.csv:417` **desc_job_marshal** — heiro encarregado das forçComormadas. Queo o gover
- `02_interface_geral.csv:419` **desc_job_spymaster** — argo é responsável por todComos questões de intrig
- `02_interface_geral.csv:511` **action_inquisition_desc** — iritualName] para cuidar dComolmas perdidas em um 
- `02_interface_geral.csv:734` **ARMY_EXPL** — am o montante atual de todComos tropas instituídas
- `02_interface_geral.csv:787` **ARMY_EXPL_DEL** — uas levas podem ser reunidComo partir de seus domí
- `02_interface_geral.csv:788` **NAVY_EXPL_DEL** —  navais podem ser convocadComo partir de seus domí
- `02_interface_geral.csv:789` **RETINUE_EXPL_DEL** — itar§! e do tamanho de todComos tropas de convocaç
- `02_interface_geral.csv:836` **TECH_FORTIFICATIONS_CONSTRUCTION** — FortalezComoprimoradas
- `02_interface_geral.csv:855` **TECH_LEGALISM_DESC** — mais provável que as pessoComoceitem novos governa
- `02_interface_geral.csv:933` **is_not_busy_trigger_tooltip** — tes, caça, viagens ou outrComotividades especiais\
- `02_interface_geral.csv:1070` **monothelite_DESC** — umana quanto uma divina, mComopenas uma única vont
- `02_interface_geral.csv:1071` **sunni_DESC** — tureza política. Os sunnitComoceitaram o primeiro 
- `02_interface_geral.csv:1075` **druze_DESC** — ismaelita do Islã xiita, mComopresenta muitas cara
- `02_interface_geral.csv:1111` **RELIGION_UNIT_MODIFIER** — Modificador para todComos Unidades e Domínio
- `02_interface_geral.csv:1154` **DE_JURE_CHECKBOX_DESC** — resenteo regiões geográficComontigas e tradicionai
- `02_interface_geral.csv:1191` **DYNA_F_ONLYMEN_TT** — Filtrar e excluir todComos mulheres sem filho
- `02_interface_geral.csv:1402` **GOV_VASSAL_CALL_TO_ARMS_DESC** — e $GOVERNMENT_LIST$ para Comormas em vez de usar a
- `02_interface_geral.csv:1404` **GOV_FORCED_CONTRACT_DESC** —  fornecerão impostos e levComoo suserano em níveis
- `02_interface_geral.csv:1495` **OFFER_MARRIGE_INTERACTION_LONG_DESC** — ígio ao se casar com pessoComocima de sua posição\

## [ERRO] Colunas a mais — provável ";" dentro do texto (o jogo corta o texto ali) — 20

- `01_menus_e_configs.csv:96` **SM_COMPRESSAUTOSAVES** — 27 colunas: …Condensar S.A
- `01_menus_e_configs.csv:374` **LOADING_TIP_51** — 16 colunas: …o vem antes de uma filha mais velha sem.
- `02_interface_geral.csv:205` **feudal_tax_0_desc** — 16 colunas: …ores feudais estão isentos de tributação
- `02_interface_geral.csv:213` **tribal_contract_desc** — 16 colunas: …ibos de fornecer tropComoo seu suserano.
- `02_interface_geral.csv:376` **title_cupbearer_desc** — 16 colunas: …O veneno é sempre um perigo
- `02_interface_geral.csv:564` **duel_tooltip_excommunicated** — 16 colunas: …stá §YExcomungado§! na mesma religião.\n
- `02_interface_geral.csv:747` **WONDER_UPGRADE_TICKING_COST_TT** — 16 colunas: …Custo mensal
- `02_interface_geral.csv:748` **WONDER_STAGE_TICKING_COST_TT** — 16 colunas: …Custo mensal
- `02_interface_geral.csv:766` **LIEGE_LEVY_DESC_LIEGE_TOTAL** — 17 colunas: …evantar $PERC$ ( §Y$NUM$§! ) devido a:\n
- `02_interface_geral.csv:791` **LIEGE_LEVY_DESC_COULD_SUPPLY** — 17 colunas: …ia fornecer no máximo §Y$NUM$§! $TYPE$\n
- `02_interface_geral.csv:792` **LIEGE_LEVY_DESC_CROWN** — 17 colunas: …a Coroa definindo o mínimo para: $VALUE$
- `02_interface_geral.csv:1079` **aztec_DESC** — 18 colunas: …i, deus da guerra e do sacrifício humano
- `02_interface_geral.csv:1642` **title_cupbearer_desc** — 16 colunas: …O veneno é sempre um perigo
- `02_interface_geral.csv:1764` **DYN2_DESC** — 16 colunas: …expansão constante das terras da família
- `02_interface_geral.csv:1774` **DYN13_DESC** — 16 colunas: … No entanto, tudo isso se provou efêmero
- `03_sociedade_e_geopolitica.csv:111` **e_france** — 16 colunas: …França
- `03_sociedade_e_geopolitica.csv:443` **CLAIMS_TOOLTIP_DELAYED** — 16 colunas: …eivindicações podem ser fortes ou fracas
- `03_sociedade_e_geopolitica.csv:507` **CLAIMS_TOOLTIP_DELAYED** — 16 colunas: …eivindicações podem ser fortes ou fracas
- `03_sociedade_e_geopolitica.csv:527` **OPEN_TREASURY_EMPTY** — 16 colunas: …§RNão é possível abrir
- `03_sociedade_e_geopolitica.csv:530` **MODIFIER_COMBAT_RATING_DESC** — 16 colunas: …enho em duelos contra outros personagens

## [ERRO] palavra quebrada pela substituição "and"→"e" (ex.: grande→gree) — 18

- `02_interface_geral.csv:11` **STAT_DEMESNE_SIZE_DESC** — nio for inaceitavelmente gree, você começará a so
- `02_interface_geral.csv:186` **city_tax_3_desc** — e os burgueses façam uma gree contribuição financ
- `02_interface_geral.csv:211` **feudal_tax_3_desc** — nhores feudais façam uma gree contribuição financ
- `02_interface_geral.csv:221` **tribal_contract_3_desc** — ue as tribos forneçam um gree contingente de trop
- `02_interface_geral.csv:304` **temple_contract_3_desc** — cipes-bispos forneçam um gree contingente de trop
- `02_interface_geral.csv:315` **temple_tax_3** — Imposto sobre grees igrejas
- `02_interface_geral.csv:365` **title_master_of_the_horse_desc** — poder, continua sendo de gree importância. Embora
- `02_interface_geral.csv:367` **title_high_almoner_desc** — a tarefa é uma figura de gree importância.
- `02_interface_geral.csv:503` **MNM.70013.d** — _commeer.GetManWoman] de gree talento militar, ch
- `02_interface_geral.csv:542` **MINOR_TITLES_INSTANT** —  honorários e títulos de comeante.
- `02_interface_geral.csv:543` **SHOW_COMMeERS_ONLY** — Mostrar apenas comeantes
- `02_interface_geral.csv:544` **AUTO_ASSIGN_COMMeERS** — Atribuir comeantes automaticamente
- `02_interface_geral.csv:571` **NO_CeIDATES** — §RNenhum ceidato válido§!
- `02_interface_geral.csv:596` **MINOR_TITLES_DELAYED** — terar a opinião deles, e comeantes são usados para lid
- `02_interface_geral.csv:1054` **ASK_FOR_INVASION_TT_DESC** — s provenientes de reinos grees ou que tenham como 
- `02_interface_geral.csv:1071` **sunni_DESC** —  e xiitas tenha sido, em gree medida, de natureza
- `02_interface_geral.csv:1082` **zoroastrian_DESC** — iga da religião envolvia grees fogueiras sagradas 
- `02_interface_geral.csv:1272` **REL_CASTE_OPINIONS_DESC** — s traços de casta têm um gree impacto nas opiniõe

## [ERRO] Variáveis/comandos diferentes do inglês — 11

- `02_interface_geral.csv:503` **MNM.70013.d** — faltam ['[found_commander.GetFirstName]', '[found_commander.GetManWoman]'] · sobram ['[found_commeer.GetFirstName]', '[found_commeer.GetManWoman]']
- `02_interface_geral.csv:535` **VASSAL_OPINION_CHANGE** — faltam ['$ACTIVE$'] · sobram ['$ABOUT$']
- `02_interface_geral.csv:536` **VASSAL_OPINION_CHANGE** — faltam ['$ACTIVE$'] · sobram ['$ABOUT$']
- `02_interface_geral.csv:560` **TITLE_MADE_PRIMARY_LOG** — faltam ['$PRONOUN$'] · sobram []
- `02_interface_geral.csv:564` **duel_tooltip_excommunicated** — faltam ['[From.GetTitledFirstName]', '[Root.GetTitledFirstName]'] · sobram []
- `02_interface_geral.csv:1046` **POPE_AIREASON_MODIFIER_RULER_PATIENT_TARGET** — faltam ['[FromFrom.GetTitledFirstName]'] · sobram ['[From From.GetTitledFirstName]']
- `02_interface_geral.csv:1047` **POPE_AIREASON_MODIFIER_RULER_PATIENT_NEGATIVE_TARGET** — faltam ['[FromFrom.GetTitledFirstName]'] · sobram ['[From From.GetTitledFirstName]']
- `02_interface_geral.csv:1264` **REL_CONCUBINAGE_DESC** — faltam ['$NAME$'] · sobram []
- `02_interface_geral.csv:1325` **MONTHLY_CHARACTER_PIETY** — faltam ['$PIETYNAME$'] · sobram []
- `02_interface_geral.csv:1540` **OFFER_SUCCESSION_MARRIGE_INTERACTION_2B** — faltam ['$MYPARTY$'] · sobram []
- `02_interface_geral.csv:1699` **INTERACTION_REQ_REC_IS_DJ_LIEGE_OR_ADJ** — faltam ['[Recipient.GetTitledFirstName]'] · sobram ['[Destinatário.GetTitledFirstName]']

## [ERRO] Espaço na chave (chave grudada no texto ou espaço extra) — 9

- `00_traducao_lotes.csv:2139` **'Army Maintenance'**
- `00_traducao_lotes.csv:2140` **'Navy Maintenance'**
- `00_traducao_lotes.csv:2146` **'§WWorld Religions'**
- `00_traducao_lotes.csv:2155` **'§bRevolt Risk:'**
- `00_traducao_lotes.csv:2156` **'§bMax Attrition:'**
- `00_traducao_lotes.csv:2162` **'Take Action'**
- `02_interface_geral.csv:24` **'STAT_MARTIAL_DESCA habilidade marcial é importante para os comandantes'**
- `02_interface_geral.csv:415` **'job_viceroy name'**
- `04_sistemas_e_mescelanea.csv:15` **'§bSupply Limit:'**

## [ERRO] Acentos corrompidos (texto UTF-8 colado em arquivo cp1252: "Ã§", "Ã£"…) — 4

- `01_menus_e_configs.csv:318` **LOADING_TIP_12** — Ã¡ … As Ordens Militares não lutarão contra seus irmãos de fé. Te
- `01_menus_e_configs.csv:319` **LOADING_TIP_15** — Ã§ … Você pode clicar com o botão direito em uma mensagem recebid
- `01_menus_e_configs.csv:324` **LOADING_TIP_18** — Ã­ … Se Você não tem filhos e é idoso, seus familiares podem exig
- `01_menus_e_configs.csv:325` **LOADING_TIP_20** — Ã­ … Quanto maior é a autoridade de uma religião é desgastada, ma

## [ERRO] Comando [..] traduzido ou com espaço (deve ficar igual ao inglês) — 3

- `02_interface_geral.csv:1046` **POPE_AIREASON_MODIFIER_RULER_PATIENT_TARGET** — [From From.GetTitledFirstName]
- `02_interface_geral.csv:1047` **POPE_AIREASON_MODIFIER_RULER_PATIENT_NEGATIVE_TARGET** — [From From.GetTitledFirstName]
- `02_interface_geral.csv:1699` **INTERACTION_REQ_REC_IS_DJ_LIEGE_OR_ADJ** — [Destinatário.GetTitledFirstName]

## [ERRO] "Você" com maiúscula no meio da frase — 2

- `01_menus_e_configs.csv:322` **LOADING_TIP_16** — Se Você tiver investidura l
- `01_menus_e_configs.csv:324` **LOADING_TIP_18** — Se Você não tem filhos e é 

## [ERRO] Código de cor incompleto (§ sem letra/!) — 2

- `02_interface_geral.csv:64` **MAPMODE_DYNASTY** — §YDinastias§
- `02_interface_geral.csv:1115` **ANTI_POPE_CREATION_DESC** — rá §R$PRESTIGE_COST$§ de Prestíg

## [ERRO] Duas entradas coladas na mesma linha (falta quebra de linha) — 1

- `01_menus_e_configs.csv:96` **SM_COMPRESSAUTOSAVES** — STRAIGHTEN_UP

## [ERRO] Texto PT vazio — 1

- `02_interface_geral.csv:1449` **string_DE_endingIN**

## [ERRO] Número ímpar de "$" (variável $X$ quebrada) — 1

- `02_interface_geral.csv:1540` **OFFER_SUCCESSION_MARRIGE_INTERACTION_2B** — Propor que [ActorExtra.GetTitledFirstName] e [RecipientExtra.GetTitled

