# Digestoř Amica OKC 951S: LED místo halogenů

**Máme:** digestoř se dvěma halogeny G4 12 V / 20 W, které napájí elektronické trafo TCI SHARK60 (zátěž 10–60 W). Světla spíná a 5 s stmívá triak na řídicí desce.

**Chceme:** dvě LED G4. Na původním trafu nesvítí, protože jsou pro něj moc malá zátěž.

**Uděláme:** trafo nahradí malý LED zdroj **TLPS-12-6** a na jeho vstup přijde **RC člen: 4× 100 Ω v sérii s kondenzátory 390 + 100 nF (490 nF)**, jištěný pojistkou. Bez něj by LED po vypnutí blikaly.

Vyzkoušeno s odpory 220 + 150 Ω, 15. 12. 2026 se 4× 100 nF a 18. 12. se samotným C1 (390 nF): LED svítí stabilně, po vypnutí neblikají. Finální sestava (490 nF, 4× 100 Ω) má proti blikání větší rezervu, odpory 4× 100 Ω se vyzkouší až na finální desce.

![Hotový RC člen v krabičce z černého PETG](foto/deska-v-krabicce.jpg)

![Schéma celého zapojení](kicad/zapojeni.png)

## Proč RC člen

Na řídicí desce digestoře (EAE-3T) je přes triak a odrušovací cívku L2 **kondenzátor C13 100 nF X2** (viz [Řídicí deska digestoře](#řídicí-deska-digestoře)). Ještě než byla deska otevřená, vyšlo to stejně ze dvou měření napětí na vstupu zdroje při zhasnutém světle:

| Kondenzátory na zdroji | Naměřeno | C13 = C · U / (230 − U) | LED po vypnutí |
|---|---|---|---|
| 300 nF | 56 V~ | 97 nF | slabě bliká |
| **400 nF** | **46 V~** | **100 nF** | **nebliká** |
| 390 nF (C1, 18. 12.) | 46 V~ | 98 nF | nebliká |
| 490 nF (C1 + C2, finální) | 38 V~, spočítáno | 98 nF | nemá blikat |

- **Po vypnutí** C13 propouští pár mA a zdroj by z nich nabíhal a blikal. Se 400 nF na vstupu mu zbylo jen 46 V~, a to mu na start nestačí, ale rezerva je malá: při síti o 10 % vyšší by to bylo 72 V ve špičce, kde už zdroj naskočit může. S 490 nF to bude asi 38 V~. Kapacita musí být aspoň 4× větší než C13, tedy **nejméně 400 nF**, s rezervou kolem 500 nF.
- **Po zapnutí** potřebuje triak proud hned, jak dostane pulz do gate, jinak se zase zavře. Zdroj sám bere proud jen kolem vrcholu sinusovky, kondenzátor ho dodá okamžitě.
- **Odpory** omezí špičku proudu, kterým se kondenzátor přebíjí přes triak, na 0,8 A (při zhasínání 1,3 A). Ztrátu určuje kapacita, ne odpor: trvale asi **2,9 W**, tedy 0,73 W na každý ze čtyř odporů. Povrch bude mít odhadem 55 °C na volném vzduchu a 65–70 °C v krabičce. PETG měkne kolem 75–80 °C, proto mají odpory kolem sebe vzduch a krabička se po montáži kontroluje.
- **Pojistka** hlídá zkrat kondenzátoru. U třídy X2 je vzácný, ale odpory by pak zůstaly samy na 230 V a topily by 132 W. Teklo by jen 0,6 A, což jistič nevypne. Pojistka T 200 mA ano, během několika sekund. Běžně jí teče kolem 0,1 A.

Interaktivní simulace bez RC členu a s ním: [`rc-triak.html`](rc-triak.html), online <https://claude.ai/artifact/DWTekKRZ6fz2Qa57h8zobM>.

## Spotřeba

| Při svícení | Halogeny | LED |
|---|---|---|
| Žárovky | 2× 20 W = 40 W | 2× 1,9 W = 3,8 W |
| Ztráta trafa / zdroje | asi 3–4 W | asi 1 W |
| RC člen (R1–R4) | – | asi 2,9 W |
| Vybíjecí odpory (R5, R6) | – | 0,08 W |
| C13 a cívka L2 na desce digestoře | téměř 0 | asi 0,5 W |
| **Celkem** | **asi 43 W** | **asi 8 W** |

O 81 % méně, při hodině svícení denně zhruba 13 kWh ročně. Ztráty trafa a zdroje jsou odhad (u zdroje s účinností 80 %), ztráta RC členu a C13 je ze simulace.

## Součástky

| Pozice | Součástka | Kde | Ks |
|---|---|---|---|
| zdroj | TLPS-12-6, 12 V / 6 W, IP67, 36 × 26 × 23 mm (s úchyty 56 mm) | máme | 1 |
| LED | EMOS Classic JC G4 1,9 W, 200 lm, 12 V | máme | 2 |
| C1 | odrušovač 0,47 µF (474M) **X2** 275 V~, rozteč 22,5 mm, do 26,5 × 7 × 17 mm; náš kus má naměřeno 390 nF | [GME 121-271](https://www.gme.cz/v/1492303/faratronic-cfac-470n-275vac-m-rm225-mkp62-foliovy-kondenzator) | 1 |
| C2 | odrušovač 0,1 µF **X2** 275 V~, rozteč 10 mm, 13 × 6 × 12 mm | máme | 1 |
| F1 | pojistka 5 × 20 mm **T** 200 mA / 250 V (pomalá) | [GME 633-110](https://www.gme.cz/v/1512224/siba-fst-5x20-200ma-250v-pojistka-trubickova) | 1 + náhradní |
| držák F1 | PTF78 + kryt BS232, do desky, rozteč 22,6 mm | [GME 829-070](https://www.gme.cz/v/1512895/stelvio-kontek-ptf78bs232-pojistkove-pouzdro-do-dps) | 1 |
| R1–R4 | 100 Ω 5 W cementový, 22 × 10 × 10 mm | [GME 114-016](https://www.gme.cz/v/1494139/gym-cym-rmo-100r-5w-5-keramicky-rezistor) | 4 |
| R5, R6 | 470 kΩ 0,6 W, vybíjecí | [GME 110-137](https://www.gme.cz/v/1493083/gym-cym-rm-470k-06w-1-0207-metalizovany-rezistor), minimální odběr 5 ks | 2 |
| X1, X2 | svorkovnice do DPS 2pól, 5 mm, 250 V | [GME 821-017](https://www.gme.cz/v/1496622/ptr-ak500-2ds-50-v-grey-svorkovnice-2pol-roztec-5mm-175a-250v-vstup-90-sroub) | 2 |
| deska | **RADEMACHER UP830EP**, 160 × 100 mm, cuprextit, oddělené body 2,54 mm, díry 1 mm | [GME 661-054](https://www.gme.cz/v/1508180/rademacher-up830ep-univerzalni-spoj-160x100mm) | 1 |
| vruty | Ø 2,85 mm, pod deskou smí vyčnívat nejvýš 7 mm (naše 6,2 mm), hlava do Ø 9 mm; 4 na desku, 2 na víko | máme | 6 |

**Kondenzátory před pájením přeměřit:** dohromady mají mít 450–520 nF. C1 s označením 474M má toleranci ±20 %, náš kus má jen 390 nF (druhý 375 nF), proto k němu paralelně C2. Pod 400 nF můžou LED po vypnutí blikat, nad 520 nF víc hřejí odpory a triak má menší napěťovou rezervu.

Místo UP830EP poslouží každá deska s **oddělenými** body 2,54 mm a aspoň 28 × 22 dírami. Desky s pásky nebo propojenými skupinami děr se na 230 V nehodí.

## Deska

28 × 22 děr (71,1 × 55,9 mm), aby se krabička vešla do 90 × 70 mm. Vlevo svorky, pojistka, C1, vybíjecí odpory a nad nimi C2, vpravo čtyři výkonové odpory naležato pod sebou, 5 mm nad deskou.

![Osazená deska](kicad/render-3d.png)

Hotová deska shora a zespodu. Na fotkách je otočená o 180° proti plánkům: shora jsou svorkovnice vpravo, zespodu vlevo.

<p><img src="foto/deska-shora.jpg" width="49%" alt="Hotová deska shora"> <img src="foto/deska-zespodu.jpg" width="49%" alt="Hotová deska zespodu, spoje z holého drátu"></p>

Díry se číslují (sloupec, řada) **od jedničky, sloupec zleva a řada shora**, při pohledu na stranu součástek (bez mědi) se svorkovnicemi vlevo. Díra (1, 1) je vlevo nahoře. Černé kruhy jsou čtyři díry pro šrouby: vrtají se přímo do děr **(2, 2), (27, 2), (2, 21) a (27, 21)**.

**Shora**, strana součástek:

![Plánek shora s čísly děr](kicad/plan-shora.png)

**Zespodu**, strana pájení, zrcadlově, tak jak desku držíš při pájení. Silné čáry jsou spoje. Nekříží se, takže stačí ohnuté vývody a holý drát:

![Plánek zespodu s čísly děr](kicad/plan-zespodu.png)

| Součástka | Díry |
|---|---|
| X2 (N) | (2, 16) a (2, 18) |
| X1 (L′) | (2, 12) a (2, 14) |
| F1, držák pojistky | (6, 10) a (6, 19) |
| C1 | (10, 10) a (10, 19) |
| C2 nastojato, natočený podél řady 7 | (8, 7) a (12, 7) |
| R6 nastojato | (13, 13)–(13, 15), tělo v (13, 13) |
| R5 nastojato | (13, 17)–(13, 19), tělo v (13, 17) |
| R1, R2, R3, R4 naležato | řady 4, 9, 14, 19 (shora), vždy sloupce 15 a 25 |

| Uzel | Spoje zespodu |
|---|---|
| L′ | (2, 14)–(2, 12)–(4, 12)–(4, 10)–(6, 10) |
| LF (L′ za pojistkou) | (6, 19)–(6, 21)–(15, 21)–(15, 19) |
| N | (2, 18)–(2, 16)–(8, 16)–(8, 19)–(13, 19) a odbočka (8, 16)–(8, 7) |
| M | (10, 10)–(13, 10); (13, 13)–(13, 4)–(15, 4); (12, 7)–(13, 7) |
| mezi odpory | (25, 4)–(25, 9); (15, 9)–(15, 14); (25, 14)–(25, 19); (13, 15)–(13, 17) |

### Postup

1. Desku nařezat na 28 × 22 děr: řezat skrz další řadu děr za nimi nebo mezi řadami, ne skrz krajní díry, jinak se montážní díry vylomí. Díry (2, 2), (27, 2), (2, 21) a (27, 21) převrtat na Ø 3,2 mm (stačí až 3,5 mm) a desku vyzkoušet v krabičce. Díry pro držák pojistky (6, 10) a (6, 19) převrtat na 1,5 mm.
2. Zapájet svorkovnice otvory pro vodiče ven z desky. Kdyby vývody nešly do děr, převrtat je na 1,3 mm.
3. Mezi svorkami N a L′ odloupnout prázdné plošky (2, 15) a (3, 15), třeba zahřátím páječkou. Je tam plných 230 V.
4. Zapájet držák pojistky, C1, C2 a vybíjecí odpory. Držák i C1 mají rozteč o 0,3 mm menší než 9 děr, C2 o 0,2 mm menší než 4 díry, vývody stačí lehce přihnout. Vývody ohnout podle obrázku zespodu a spojit.
5. Odporům R1–R4 ohnout vývody na rozteč 25,4 mm (10 děr). Při pájení je podložit 5mm proužkem a ten pak vytáhnout.
6. Propojit řetěz odporů a nakonec drát LF po řadě 21.
7. Vložit pojistku, nasadit kryt a **změřit ohmmetrem:** X1 → M asi 400 Ω, M → X2 asi 940 kΩ, X1 → X2 asi 940 kΩ. Nikde zkrat. Bez pojistky musí být X1 → M rozpojené. Údaj v MΩ se chvíli ustaluje, měřák nabíjí kondenzátor.
8. Po vyzkoušení očistit tavidlo a stranu pájení přelakovat izolačním lakem na plošné spoje. V digestoři je mastno a vlhko.

Projekt pro KiCad 10 je ve složce [`kicad/`](kicad/): schéma a deska `rc-clen`, celé zapojení `zapojeni`. Rozmístění se mění v [`kicad/layout.py`](kicad/layout.py), `kicad/build.sh` vše přegeneruje a zkontroluje zkraty i shodu desky se schématem.

## Krabička

Zvenku **88 × 67 × 32 mm** včetně víka, z PETG. Soubory pro tisk: [`krabicka-telo.stl`](krabicka/krabicka-telo.stl) a [`krabicka-viko.stl`](krabicka/krabicka-viko.stl), parametrický model [`krabicka.scad`](krabicka/krabicka.scad). Po změně modelu vše přegeneruje `krabicka/build.sh`.

![Krabička otevřená se součástkami a zavřená](krabicka/nahled.png)

- **Tisk:** tělo dnem dolů, víko vnější plochou dolů, bez podpěr, 3–4 perimetry, výplň asi 25 %.
- **Deska** se spustí shora na čtyři sloupky a přišroubuje vruty Ø 2,85 mm. Předvrt ve sloupcích má 2,3 mm a je hluboký 7 mm; kdyby vrut šel ztuha, převrtat ho na 2,5 mm.
- **Kabely** vedou dvěma otvory Ø 7 mm ve stěně u svorek, nad nimi jsou vyrytá písmena **L** a **N**. Otvor L je naproti svorkovnici X1, otvor N naproti X2. Nejpřehlednější je vést otvorem L oba vodiče L (L′ z desky digestoře a L zdroje) a otvorem N oba N; plášť kabelu zdroje se pak odizoluje kousek před krabičkou. Na každou dvojici dát zevnitř stahovací pásku, aby nešla vytrhnout.
- **Víko** se na straně odporů zasune jazýčky do štěrbin ve stěně, u kabelů ho drží dva stejné vruty.
- **Větrání** je ve víku nad odpory a ve stěnách kolem nich, nezakrývat.

Odpory mají k delším stěnám 7 mm, k pravé stěně 13 mm a k víku 5 mm. Nad C1 zbývají 3 mm, nad C2 asi 8 mm, nad krytem pojistky asi 4 mm (výška krytu je odhad, po koupi přeměřit). Pojistka se mění po sundání víka.

## Montáž do digestoře

1. **Odpojit digestoř ze zásuvky** nebo vypnout jistič. Vyfotit zapojení trafa SHARK60 a odpojit ho.
2. **Vstup:** do X1 drát L′ z řídicí desky a L zdroje, do X2 drát N z desky a N zdroje. Dráty z desky jsou ty dva, které vedly do PRI trafa. Když nejde poznat, který je který, nevadí, RC člen i zdroj fungují v obou směrech. Jen nikdy nesmí oba dráty z desky skončit ve stejné svorkovnici, to by byl zkrat.
3. **Výstup:** +12 V a − zdroje na dva dráty, které vedly ze SEC ke světlům. Na polaritě nezáleží, LED mají usměrňovač.
4. Osadit LED. Piny neohýbat silou, vedou rovnou do destičky s elektronikou.
5. Zdroj i krabičku upevnit, nejlépe na místo po trafu. Vše musí být kryté proti dotyku.
6. Zapnout, vypnout a zkontrolovat, že LED neblikají. Po zhasnutí má být na X1–X2 asi 38 V~, v pořádku je do 46 V~. Pak nechat 30 minut svítit a po odpojení ze zásuvky ověřit, že krabička nikde neměkne, hlavně víko nad odpory.

## Proudy a napětí v obvodu

Spočítáno stejným modelem, jaký je v [`rc-triak.html`](rc-triak.html), pro C1 470 nF. S finálními 490 nF jsou proud RC členem a ztráty v R1–R4 asi o 5 % vyšší a napětí na triaku asi o 4 V vyšší, ostatní se mění zanedbatelně. Kontrola: součet ztrát souhlasí s příkonem ze sítě na 0,2 % a pro zkoušených 400 nF dává ve zhasnutém stavu 45 V~, naměřeno bylo 46 V~. Hodnoty jsou **efektivní / špička**, sloupec Zhasíná je nejvyšší špička během těch 5 s.

### Proud ve větvích

| Větev | Svítí | Zhasíná | Zhasnuto |
|---|---|---|---|
| Přívod ze sítě | 97 mA / 0,78 A | 6,1 A | 6,0 / 8 mA |
| Triak | 119 mA / 1,4 A | 6,6 A | 0 |
| C13 na desce (přes triak a L2) | 32 mA / 0,65 A | 1,1 A | 6,0 / 8 mA |
| RC člen (F1, R1–R4, C1, C2) | 83 mA / 0,78 A | 1,3 A | 5,9 / 8 mA |
| Vstup zdroje | 45 mA / 0,17 A | 5,5 A | 0,8 / 3 mA |
| Vybíjecí odpory R5, R6 | 0,3 mA | 0,3 mA | 0,05 mA |
| Výstup 12 V do obou LED | 0,32 A | 0,32 A | 0 |

- **Svítí:** deska sepne triak, kondenzátor se přebije a hned potom si vezme proud zdroj. Proto jsou špičky mnohonásobně vyšší než efektivní hodnota.
- **Zhasíná:** těch 5–6 A jsou krátké nabíjecí pulzy zdroje na úplném konci zhasínání. Nejdou přes RC člen a závisí na vnitřku zdroje, který je v modelu jen odhadnutý.
- **Zhasnuto:** triak nevede. Jediná cesta je přes C13 a RC člen v sérii: 230 V · 2π · 50 Hz · 82,5 nF = 6,0 mA.

### Napětí a ztráty na součástkách

| Součástka | Napětí, když svítí | Nejvyšší špička* | Ztráta, když svítí | Co snese |
|---|---|---|---|---|
| F1 | zanedbatelné | 358 V po přepálení | zanedbatelná | 250 V~ |
| R1–R4, každý | 8 / 78 V | 144 V | 0,69 W, při zhasínání až 1,6 W | 5 W, 350 V |
| C1 a C2 | 273 / 325 V, 83 mA | 358 V | zanedbatelná | 275 V~, tedy 389 V špička |
| R5, R6, každý | 136 / 162 V | 179 V | 0,04 W | 0,6 W, 250 V |
| Vstup zdroje | 275 / 325 V | 358 V | 4,8 W včetně LED | stejná špička jako přímo na síti |
| Triak BTA12-600BW | 111 / 309 V | **577 V** | pod 0,1 W (odhad) | 600 V, 12 A |
| C13 na desce | 110 / 305 V | 577 V | zanedbatelná | 275 V~ X2 (389 V špička), krátké přepětí při zhasínání snese |
| Cívka L2 a triak (vybíjení C13) | – | – | asi 0,5 W dohromady, při zhasínání až 1,4 W | L2 4,6 mH / 0,76 A, teče jí 0,12 A |

\* Při zhasínání a síti o 10 % vyšší.

- **Ztráta v R1–R4** vyjde i ručně: kondenzátor se přebíjí 100× za sekundu o asi 340 V, tedy 100 · ½ · 490 nF · (340 V)² ≈ 2,8 W.
- **Naše součástky** mají rezervu všechny. Nejmenší je u C1 a C2, 8 % při síti o 10 % vyšší.
- **C13 na desce digestoře zatěžujeme víc než halogeny.** Nabíjí se teď v každé půlvlně asi na 300 V a při sepnutí triaku se vybije přes cívku L2. Odpor v sérii nemá a nepotřebuje, proud omezí cívka asi na 1,4 A. Energie asi 0,5 W skončí v cívce a triaku, které jsou na to dost velké. S halogeny byla ztráta téměř nulová. Simulace počítá C13 jako snubber s odporem 470 Ω přímo přes triak; na napětí ve vypnutém stavu ani na ztrátu v R1–R4 to vliv nemá.

## Řídicí deska digestoře

Deska **EAE-3T** (EAE Elektronik). Světla spíná triak **BTA12-600BW** (600 V, 12 A, typ „snubberless“), řízený optotriakem **MOC3052** (bez spínání v nule, tedy fázové řízení). Zapojení světelné části je dohledané z fotek a ověřené ohmmetrem 18. 12. 2026, kromě odporu R<sub>m</sub>:

```
svorka 230V (L) ──┬───────────┬── A2 ┤TRC1 BTA12-600BW├ A1 ──┬── L2 4,6 mH / 0,76 A ──┬── svorka Z → L′ (RC člen, zdroj)
                  │           │                              │                        │
                  │      Rm (SMD 111)                   Rg 1 kΩ (SMD 102)             │
                  │           │                              │                        │
                  │     MOC3052 vývod 6        G ────────────┘                        │
                  │           MOC3052 vývod 4 ── G                                    │
                  └───────────────────── C13 100 nF / 275 V X2 ───────────────────────┘
```

- **C13 vede přes triak i cívku L2.** Je to odrušovací filtr stmívače, ne snubber s odporem. Při sepnutí se C13 vybíjí přes cívku, která proud omezí. Ve vypnutém stavu jím teče svod, kvůli kterému potřebuje náš C1 aspoň 400 nF.
- **R<sub>g</sub> 1 kΩ mezi G a A1** drží gate proti nechtěnému sepnutí rušením. Pájecí ploška u cívky je A1, druhý krajní vývod triaku je G, prostřední A2.
- **Zkouška bez R<sub>g</sub>** (18. 12., odpor dočasně vypájený v domnění, že patří ke snubberu): bez RC členu LED bliká, s 300 nF bliká po vypnutí, se 400 nF je v pořádku a teplota odporů je stejná jako 15. 12. Vypájení svod nezměnilo, R<sub>g</sub> patří zpátky.
- Celé schéma i s deskou digestoře: [`kicad/zapojeni.png`](kicad/zapojeni.png).

## Dobré vědět

- **Před každým zásahem** vypnout jistič a na svorkách změřit napětí. Vybíjecí odpory srazí 325 V pod 34 V asi za sekundu.
- **Zhasínání trvá 5 s:** LED svítí naplno a pak zhasnou. Plynule ztmavnout nemůžou, zdroj není stmívatelný.
- **Trvale ztlumené světlo nepoužívat.** Kdyby ho digestoř uměla, odpory by dostávaly až 6,9 W místo 2,9 W.
- **Začnou-li LED znovu blikat**, zkontrolovat nejdřív pojistku. Zdroj je připojený před ní, takže s přepálenou dál dostává proud, ale bez RC členu bliká po vypnutí a podle simulace i při svícení. Přepálená pojistka znamená nejspíš proražený C1 nebo C2, proražený pak vyměnit také. Když je pojistka v pořádku a bliká se jen po vypnutí, kondenzátory zestárly a ztratily kapacitu.
- **Kondenzátor na 275 V~ stačí.** Údaj je efektivní hodnota střídavého napětí, ve špičce to je 389 V. Na C1 a C2 je nejvýš špička sítě, 325 V (při síti o 10 % vyšší 358 V). Skok až 525 V při sepnutí triaku je rozdíl mezi sítí a nabitým kondenzátorem a zachytí ho odpory, na každý připadne asi 130 V.
- **Triak je při zhasínání víc namáhaný:** kondenzátor drží napětí minulé půlvlny, takže krátce blokuje asi 525 V místo 325 V. Při síti o 10 % vyšší je to s 490 nF asi 581 V (ze simulace). Triak BTA12-600BW má 600 V, takže rezerva je malá a kapacita se už nemá zvětšovat. Obě kapacity jsou změřené, tolerance ±20 % tu proto nehraje roli.
- **Kdyby zlobila tlačítka nebo motor**, RC člen odpojit, může desku rušit.

Jak jsme k řešení došli a co se zavrhlo, je v [HISTORIE.md](HISTORIE.md).
