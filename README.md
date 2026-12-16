# Digestoř Amica OKC 951S: LED místo halogenů

**Máme:** digestoř se dvěma halogeny G4 12 V / 20 W, které napájí elektronické trafo TCI SHARK60 (zátěž 10–60 W). Světla spíná a 5 s stmívá triak na řídicí desce.

**Chceme:** dvě LED G4. Na původním trafu nesvítí, protože jsou pro něj moc malá zátěž.

**Uděláme:** trafo nahradí malý LED zdroj **TLPS-12-6** a na jeho vstup přijde **RC člen: 4× 100 Ω v sérii se 4× 100 nF**. Bez něj by LED po vypnutí blikaly.

Vyzkoušeno 15. 12. 2026 s odpory 220 + 150 Ω: LED svítí stabilně, po vypnutí neblikají. Finální 4× 100 Ω se má podle simulace chovat stejně, jen každý odpor hřeje méně.

![Schéma celého zapojení](kicad/zapojeni.png)

## Proč RC člen

Na řídicí desce je přes triak **snubber asi 100 nF**. Vychází to ze dvou měření napětí na vstupu zdroje při zhasnutém světle:

| Kondenzátory na zdroji | Naměřeno | Snubber C<sub>s</sub> = C · U / (230 − U) | LED po vypnutí |
|---|---|---|---|
| 300 nF | 56 V~ | 97 nF | slabě bliká |
| **400 nF** | **46 V~** | **100 nF** | **nebliká** |

- **Po vypnutí** snubber propouští pár mA a zdroj by z nich nabíhal a blikal. Se 400 nF na vstupu mu zbude jen 46 V~, a to mu na start nestačí. Kapacita musí být aspoň 4× větší než snubber.
- **Po zapnutí** potřebuje triak proud hned, jak dostane pulz do gate, jinak se zase zavře. Zdroj sám bere proud jen kolem vrcholu sinusovky, kondenzátory ho dodají okamžitě.
- **Odpory** omezí špičku proudu triakem na asi 1 A. Ztrátu určuje kapacita, ne odpor: trvale asi **2 W**, tedy 0,5 W na každý ze čtyř odporů. Povrch bude mít odhadem 50–60 °C, což kondenzátorům (do 110 °C) ani PETG nevadí.

Interaktivní simulace bez RC členu a s ním: [`rc-triak.html`](rc-triak.html), online <https://claude.ai/artifact/DWTekKRZ6fz2Qa57h8zobM>.

## Spotřeba

| Při svícení | Halogeny | LED |
|---|---|---|
| Žárovky | 2× 20 W = 40 W | 2× 1,9 W = 3,8 W |
| Ztráta trafa / zdroje | asi 3–4 W | asi 1 W |
| RC člen (R1–R4) | – | asi 2,1 W |
| Vybíjecí odpory (R5, R6) | – | 0,08 W |
| **Celkem** | **asi 43 W** | **asi 7 W** |

O 84 % méně, při hodině svícení denně zhruba 13 kWh ročně. Ztráty trafa a zdroje jsou odhad (u zdroje s účinností 80 %), ztráta RC členu je ze simulace.

## Součástky

| Pozice | Součástka | Kde | Ks |
|---|---|---|---|
| zdroj | TLPS-12-6, 12 V / 6 W, IP67, 36 × 26 × 23 mm (s úchyty 56 mm) | máme | 1 |
| LED | EMOS Classic JC G4 1,9 W, 200 lm, 12 V | máme | 2 |
| C1–C4 | odrušovač 0,1 µF **X2** 275 V~, 13 × 6 × 12 mm | máme | 4 |
| R1–R4 | 100 Ω 5 W cementový, 22 × 10 × 10 mm | [GME 114-016](https://www.gme.cz/v/1494139/gym-cym-rmo-100r-5w-5-keramicky-rezistor) | 4 |
| R5, R6 | 470 kΩ 0,6 W, vybíjecí | [GME 110-137](https://www.gme.cz/v/1493083/gym-cym-rm-470k-06w-1-0207-metalizovany-rezistor), minimální odběr 5 ks | 2 |
| X1, X2 | svorkovnice do DPS 2pól, 5 mm, 250 V | [GME 821-017](https://www.gme.cz/v/1496622/ptr-ak500-2ds-50-v-grey-svorkovnice-2pol-roztec-5mm-175a-250v-vstup-90-sroub) | 2 |
| deska | **RADEMACHER UP830EP**, 160 × 100 mm, cuprextit, oddělené body 2,54 mm, díry 1 mm | [GME 661-054](https://www.gme.cz/v/1508180/rademacher-up830ep-univerzalni-spoj-160x100mm) | 1 |
| šrouby | samořezné 3 × 8 mm (deska, hlava do Ø 6 mm) a 3 × 10 mm (víko) | | 4 + 2 |

Místo UP830EP poslouží každá deska s **oddělenými** body 2,54 mm a aspoň 34 × 15 dírami. Desky s pásky nebo propojenými skupinami děr se na 230 V nehodí.

## Deska

34 × 15 děr (86,4 × 38,1 mm). Zleva svorky, kondenzátory, vybíjecí odpory a výkonové odpory 5 mm nad deskou.

![Osazená deska](kicad/render-3d.png)

Díry se číslují (sloupec, řada) od nuly, (0, 0) je vlevo dole při pohledu shora. Černé kruhy jsou čtyři díry pro šrouby: vrtají se přímo do děr **(1, 1), (32, 1), (1, 13) a (32, 13)**.

**Shora**, strana součástek:

![Plánek shora s čísly děr](kicad/plan-shora.png)

**Zespodu**, strana pájení, zrcadlově, tak jak desku držíš při pájení. Silné čáry jsou spoje. Nekříží se, takže stačí ohnuté vývody a holý drát:

![Plánek zespodu s čísly děr](kicad/plan-zespodu.png)

| Součástka | Díry |
|---|---|
| X2 (N) | (1, 4) a (1, 6) |
| X1 (L′) | (1, 8) a (1, 10) |
| C1, C2 | (5, 1)–(5, 5) a (8, 1)–(8, 5) |
| C3, C4 | (5, 7)–(5, 11) a (8, 7)–(8, 11) |
| R5 nastojato | (10, 1)–(10, 3) |
| R6 nastojato | (11, 3)–(11, 5) |
| R1, R2, R3, R4 | sloupce 14, 19, 24, 29, vždy řady 1 a 12 |

| Uzel | Spoje zespodu |
|---|---|
| N | (1, 4)–(1, 6)–(3, 6); (8, 7)–(3, 7)–(3, 1)–(10, 1) |
| M | (5, 5)–(11, 5); (10, 5)–(10, 11); (5, 11)–(14, 11)–(14, 12) |
| L′ | (1, 8)–(1, 10)–(3, 10)–(3, 14)–(29, 14)–(29, 12) |
| mezi odpory | (14, 1)–(19, 1); (19, 12)–(24, 12); (24, 1)–(29, 1); (10, 3)–(11, 3) |

### Postup

1. Desku nařezat na 34 × 15 děr. Díry (1, 1), (32, 1), (1, 13) a (32, 13) převrtat na Ø 3,2 mm a desku vyzkoušet v krabičce.
2. Zapájet svorkovnice otvory pro vodiče ven z desky. Kdyby vývody nešly do děr, převrtat je na 1,3 mm.
3. Mezi svorkami N a L′ odloupnout prázdné plošky (1, 7) a (2, 7), třeba zahřátím páječkou. Je tam plných 230 V.
4. Zapájet kondenzátory a vybíjecí odpory, vývody ohnout podle obrázku zespodu a spojit.
5. Odporům R1–R4 ohnout vývody na rozteč 27,9 mm (11 děr). Při pájení je podložit 5mm proužkem a ten pak vytáhnout.
6. Propojit řetěz odporů a nakonec drát L′ po řadě 14.
7. **Změřit ohmmetrem:** X1 → M asi 400 Ω, M → X2 asi 940 kΩ, X1 → X2 asi 940 kΩ. Nikde zkrat. Údaj v MΩ se chvíli ustaluje, měřák nabíjí kondenzátory.
8. Po vyzkoušení očistit tavidlo a stranu pájení přelakovat izolačním lakem na plošné spoje. V digestoři je mastno a vlhko.

Projekt pro KiCad 10 je ve složce [`kicad/`](kicad/): schéma a deska `rc-clen`, celé zapojení `zapojeni`. Rozmístění se mění v [`kicad/layout.py`](kicad/layout.py), `kicad/build.sh` vše přegeneruje a zkontroluje zkraty i shodu desky se schématem.

## Krabička

Zvenku **103 × 47 × 32 mm** včetně víka, z PETG. Soubory pro tisk: [`krabicka-telo.stl`](krabicka/krabicka-telo.stl) a [`krabicka-viko.stl`](krabicka/krabicka-viko.stl), parametrický model [`krabicka.scad`](krabicka/krabicka.scad). Po změně modelu vše přegeneruje `krabicka/build.sh`.

![Krabička otevřená se součástkami a zavřená](krabicka/nahled.png)

- **Tisk:** tělo dnem dolů, víko vnější plochou dolů, bez podpěr, 3–4 perimetry, výplň asi 25 %.
- **Deska** se spustí shora na čtyři sloupky a přišroubuje šrouby 3 × 8 mm.
- **Kabely** vedou dvěma otvory Ø 7 mm ve stěně u svorek. Na každý dát zevnitř stahovací pásku, aby nešel vytrhnout.
- **Víko** se na straně odporů zasune jazýčky do štěrbin ve stěně, u kabelů ho drží dva šrouby 3 × 10 mm.
- **Větrání** je ve víku nad odpory a ve stěnách kolem nich, nezakrývat.

Odpory mají k delším stěnám 9 a 11 mm, k víku 5 mm.

## Montáž do digestoře

1. **Odpojit digestoř ze zásuvky** nebo vypnout jistič. Vyfotit zapojení trafa SHARK60 a odpojit ho.
2. **Vstup:** do X1 drát L′ z řídicí desky a L zdroje, do X2 drát N z desky a N zdroje. Dráty z desky jsou ty dva, které vedly do PRI trafa. Když nejde poznat, který je který, nevadí, RC člen i zdroj fungují v obou směrech.
3. **Výstup:** +12 V a − zdroje na dva dráty, které vedly ze SEC ke světlům. Na polaritě nezáleží, LED mají usměrňovač.
4. Osadit LED. Piny neohýbat silou, vedou rovnou do destičky s elektronikou.
5. Zdroj i krabičku upevnit, nejlépe na místo po trafu. Vše musí být kryté proti dotyku.
6. Zapnout, vypnout a zkontrolovat, že LED neblikají. Pak nechat 30 minut svítit a po odpojení ze zásuvky ověřit, že krabička nikde neměkne, hlavně víko nad odpory.

## Dobré vědět

- **Před každým zásahem** vypnout jistič a na svorkách změřit napětí. Vybíjecí odpory srazí 325 V pod 34 V asi za sekundu.
- **Zhasínání trvá 5 s:** LED svítí naplno a pak zhasnou. Plynule ztmavnout nemůžou, zdroj není stmívatelný.
- **Trvale ztlumené světlo nepoužívat.** Kdyby ho digestoř uměla, odpory by dostávaly asi 5 W místo 2 W.
- **Vrátí-li se po letech blikání ve vypnutém stavu**, zestárly kondenzátory a ztratily kapacitu. Vyměnit C1–C4.
- **Kondenzátory na 275 V~ stačí.** Údaj je efektivní hodnota střídavého napětí, ve špičce to je 389 V. Na kondenzátorech je nejvýš špička sítě, 325 V (při síti o 10 % vyšší 358 V). Skok až 515 V při sepnutí triaku je rozdíl mezi sítí a nabitým kondenzátorem a zachytí ho odpory, na každý připadne asi 130 V.
- **Triak je při zhasínání víc namáhaný:** kondenzátory drží napětí minulé půlvlny, takže krátce blokuje asi 515 V místo 325 V (při síti o 10 % vyšší 567 V, spočítáno simulací). To je pod 600 V, které mají nejslabší běžné typy jako BT136-600. Typ našeho triaku není ověřený. Deska je nejspíš EAE 3TV4/G/3B/WNF, náhradní díl Amica 1012778.
- **Kdyby zlobila tlačítka nebo motor**, RC člen odpojit, může desku rušit.

Jak jsme k řešení došli a co se zavrhlo, je v [HISTORIE.md](HISTORIE.md).
