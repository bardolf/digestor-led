# Jak jsme k řešení došli

Finální řešení je v [README.md](README.md). Tady je jen cesta k němu: co se zkoušelo, co se zavrhlo a proč.

## Proč nestačilo vyměnit žárovky

Původní trafo TCI SHARK60 V.2 je elektronické a potřebuje zátěž aspoň 10 W.

| Osazení na SHARK60 | Výsledek |
|---|---|
| 2× halogen 20 W | v pořádku |
| 2× LED | nesvítí vůbec, oscilátor trafa se nerozběhne |
| 1× halogen + 1× LED | svítí, ale LED při zhasínání bliká |

Zavrhnuto:

- **Odpor jako umělá zátěž trafa:** topil by trvale asi 10 W.
- **Kondenzátor na výstupu trafa:** elektronické trafo nesnáší kapacitní zátěž.
- **LED zdroj s ponechaným halogenem:** proudový ráz studeného vlákna a provoz blízko maxima.

## První nákup: stmívatelný zdroj GTPC-25-12-D

[GLP GTPC-25-12-D](https://www.spinanyzdroj.cz/GTPC-25-12-D-Zdroj-stmivatelny-TRIAC-12V-25W-d468.htm) (12 V / 25 W, stmívatelný triakem) by RC člen nepotřeboval a LED by plynule ztmavly. Na volné místo v digestoři je ale moc velký a kabely se k němu připojují nešikovně. Zůstává v šuplíku jako rezerva, kdyby RC člen časem přestal vyhovovat.

## Zkoušky malého zdroje TLPS-12-6 (15. 12. 2026)

| Na vstupu zdroje | Zapnuto | Vypnuto | Napětí na C ve vypnutém stavu |
|---|---|---|---|
| 1× 100 nF, bez R | svítí stabilně | periodicky bliká | – |
| 2× 100 nF, bez R | svítí | bliká beze změny | – |
| 3× 100 nF, bez R | svítí | bliká výrazně méně | 56 V~ |
| 4× 100 nF, 220 + 150 Ω | svítí | **nebliká** | 46 V~ |

Co z toho vyšlo:

- **Kondenzátor přes triak na desce má asi 100 nF.** Z dělení napětí vychází 97 nF (56 V na 300 nF) a 100 nF (46 V na 400 nF). Po otevření desky 18. 12. se potvrdilo: je to C13 100 nF X2 přes triak a cívku L2.
- **Zdroj naskakuje mezi 46 a 56 V~**, tedy při 65–80 V ve špičce. Rezerva se 4 kondenzátory je malá, proto finálně 470 nF.
- **Deska budí gate krátkými pulzy.** Po zapnutí napětí na kondenzátorech přeleze 300 V, protože triak zhasíná u vrcholu sinusovky a kondenzátory drží ±325 V. Kdyby deska gate držela, měřák by ukázal 230 V.
- **Teplota odporů** po 10 minutách: 220 Ω asi 81 °C, 150 Ω asi 69 °C, dál už nerostla. Proto finálně čtyři stejné odpory, každý s čtvrtinou ztráty.
- **Rozsvícení i zhasnutí trvá 5 s.** LED svítí naplno a pak zhasnou čistě, nanejvýš s ojedinělým sotva viditelným probliknutím.

## Varianty, které se nepoužily

- **4× 100 nF místo jednoho kondenzátoru 470 nF:** vyzkoušené a byla na ně hotová deska. Jeden kondenzátor má 2 pájené body místo 8 a větší rezervu proti blikání (spočítáno 40 V~ místo 46 V~), která zbude i po zestárnutí. Cena za to: o 27 % větší ztráta v odporech (2,8 W místo 2,2 W), špička na triaku 525 V místo 510 V a tolerance ±20 %, takže se musí přeměřit.
- **Jeden kondenzátor 330 nF:** vychází 53 V~, přesně na hranici blikání. S přidanými 100 nF by stačil, ale 470 nF je jednodušší.
- **RC člen bez pojistky:** při zkratu kondenzátoru by odpory topily 132 W a jistič by to nepoznal (0,6 A).
- **Kupovaná krabička z ABS:** KRADEX Z7C má sloupek uprostřed desky, Z45 sloupky v rozích, kvůli kterým by se deska musela vykrojit. MASZCZYK KM-55 (120 × 70 × 40 mm, GME 622-950) by desku pojal beze změny, ale je o polovinu širší než tištěná.
- **Dva odpory 220 + 150 Ω** ([220 Ω](https://www.gme.cz/v/1486838/gym-cym-rmo-220r-5w-5-keramicky-rezistor), [150 Ω](https://www.gme.cz/v/1489799/gym-cym-rmo-150r-5w-5-keramicky-rezistor)): fungují, ale s 80 °C by potřebovaly krabičku z ASA. PETG měkne kolem 75–80 °C.
- **Páčkové svorky místo desky:** jeden uzel má 5 a druhý 6 vodičů, vyšlo by to větší a méně pevné.
- **LaskaKit Half Proto Breadboard:** sousední sloupce dělí jen asi 0,7 mm mědi, což je na 230 V málo.
- **Pásové desky z GME:** CU-TA 020, 034, 036, 037, 040 a UP730EP mají díry propojené do pásků nebo skupin. Pásky by se musely přerušovat a prázdné mezi uzly strhávat. Přehlédnutý můstek by byl zkrat na 230 V.
- **Širší deska 30 × 24 děr** (krabička 93 × 70 × 42 mm): první návrh, zbytečně široký.

## Volitelně: zpožděné zapnutí LED (proti zábleskům)

Malý obvod na straně 12 V, mezi zdrojem a LED. LED rozsvítí až tehdy, když 12 V vydrží zhruba 0,15 s, a při výpadku je zhasne hned. Krátké záblesky (konec zhasínání, „duchové“ po vypnutí) tak LED vůbec neukážou. Navíc se LED rozsvěcují měkce. Neřeší ale případ, kdy zdroj vůbec nenaběhne; na to je RC.

### Schéma

```
TLPS +12 V ──┬──────────────┬──────────────► LED +  (obě LED)
             │              │
          [R1 100k]         │
             │      D1      │
        gate ●──────►|──────┘   1N4148: anoda na gate, katoda na +12 V
             │
             ├────────────────── G
             │                     Q1 IRLZ44N
         ┌───┴───┐                 D ◄──────── LED −  (obě LED)
       C1 10µF  R2 100k            S
         └───┬───┘                 │
TLPS −  ─────┴─────────────────────┴───────
```

### Součástky (~30 Kč)

| Pozice | Součástka |
|---|---|
| Q1 | MOSFET N s logickým buzením: IRLZ44N (TO-220), nebo AO3400 (SOT-23) |
| D1 | 1N4148 |
| R1, R2 | 100 kΩ, 0,25 W |
| C1 | 10 µF / 25 V, elektrolytický |

### Výpočet

- **Maximální napětí na gate:** dělič R1/R2 dává U<sub>GS</sub> = 12 V · R2 / (R1 + R2) = **6 V**. Stačí na plné otevření a je bezpečně pod limitem ±12 V (AO3400) i ±16 V (IRLZ44N).
- **Časová konstanta:** τ = (R1 ∥ R2) · C1 = 50 kΩ · 10 µF = **0,5 s**. Napětí na gate roste jako U<sub>GS</sub>(t) = 6 V · (1 − e<sup>−t/τ</sup>).
- **Začátek otevírání** (U<sub>th</sub> ≈ 1,5 V): t = −τ · ln(1 − 1,5/6) ≈ **0,14 s**.
- **Plně otevřeno** (~4 V): t = −τ · ln(1 − 4/6) ≈ **0,55 s**.
- Pulzy 12 V kratší než ~0,1 s tedy MOSFET neotevřou. Záblesky zdroje na konci zhasínání trvají desítky ms.
- **Rychlé vypnutí:** když +12 V spadne, C1 se vybije přes D1 během milisekund. Zbytek odvede R2 s τ = R2 · C1 = 1 s.
- **Ztráty:** proud LED je 2 × 1,9 W / 12 V ≈ 0,32 A. Při R<sub>DS(on)</sub> ≈ 0,03 Ω je to ~3 mW. Během náběhu je MOSFET krátce v lineárním režimu, až ~1 W po dobu ~0,5 s. Chladič není potřeba.
- **Ladění:** delší zpoždění dá větší C1 (22 µF ≈ dvojnásobek), kratší menší C1.

### Zapojení a poznámky

- Obvod patří mezi výstup zdroje a LED: **+12 V jde rovnou na LED +**, **LED − přes Q1 na − zdroje**.
- Stačí ho zapájet na kousek univerzální desky, zaizolovat bužírkou a vložit do malé krabičky. Je celý na bezpečných 12 V.
- Funguje i bez RC. Svítí-li zdroj bez RC stabilně a vadí jen záblesky, stačí tento obvod a RC odpadá i s jeho ztrátou.
- Pokud LED při zapnutí naběhnou příliš pomalu, zmenšit C1.

## Otevřená deska digestoře (18. 12. 2026)

- Na desce EAE-3T je triak BTA12-600BW, optotriak MOC3052, u triaku C13 100 nF / 275 V X2 a cívka L2 4,6 mH / 0,76 A. Zespodu SMD odpor 102 (1 kΩ, 1206).
- Odpor 1 kΩ vypadal jako odpor snubberu, který by teď byl přetížený (simulace: 0,5 W trvale v pouzdře na 0,25 W). Po vypájení ale svod ve vypnutém stavu zůstal: bez RC členu LED blikala, s 300 nF blikala po vypnutí, se 400 nF byla v pořádku. Teplota odporů 220 + 150 Ω vyšla stejně jako 15. 12.
- Prozvonění ukázalo, že odpor 1 kΩ je mezi G a A1 triaku (odpor gatu) a C13 vede z A2 na vzdálený konec cívky L2. Snubber s odporem na desce není, C13 je odrušovací filtr přes triak i cívku. Odpor patří zpátky.
- Odpor 1 kΩ připájen zpět. Na desce mezi G a A1 měří 65 Ω, protože je paralelně s vnitřním přechodem gate–A1 triaku (desítky Ω). Triak přeměřen, je v pořádku.

## Kondenzátor 470 nF má jen 390 nF (18. 12. 2026)

- Koupené odrušovače MKP62 275 V~ X2 s označením 474M (470 nF ±20 %) mají naměřeno 390 a 375 nF, tedy na spodní hraně tolerance.
- Zkouška s 390 nF místo 4× 100 nF (odpory 220 + 150 Ω): po vypnutí 46 V~, stejně jako se 4× 100 nF, LED neblikají. Z toho C13 = 390 · 46 / (230 − 46) ≈ 98 nF.
- Rezerva je ale stejně tenká jako se 4× 100 nF: při síti o 10 % vyšší by zdroj dostal ve špičce asi 72 V a mohl by naskakovat. Proto finálně C1 390 nF a k němu paralelně C2 100 nF, dohromady 490 nF a po vypnutí asi 38 V~. Ztráta v odporech vzroste z 2,8 na 2,9 W.
- Kvůli C2 by se dlouhá deska prodloužila na 37 × 15 děr a krabička na 111 mm. Místo v digestoři ale dovolí nejvýš 90 mm na délku a 70 mm na šířku, proto je deska přeskládaná na 28 × 22 děr: odpory naležato pod sebou, C2 nad C1. Krabička vyšla 88 × 67 × 32 mm.

## Po montáži (18. 12. 2026)

- Krabička je hotová, zavřená a namontovaná v digestoři.
- Zhasnutá světla jednou blikala, nanejvýš pár desítek sekund. V kuchyni přitom nic neběželo, ani motor, ani varná deska. Zatím se to nezopakovalo.
- Z jednoho případu se příčina určit nedá. Napětí po vypnutí je 38 V~ (při síti 253 V asi 42 V~), tedy pod hranicí 46–56 V~, kde zdroj při zkouškách naskakoval. V úvahu přichází delší rušení ze sítě (třeba telegram HDO), občas povolený kontakt v RC členu nebo pulzy z řídicí desky digestoře.
- **Další 100 nF paralelně (590 nF) zavrženo.** Po vypnutí by bylo 33 V~, ale triak by při zhasínání a síti o 10 % vyšší dostal ve špičce 601 V (BTA12-600BW snese 600 V) a ztráta v odporech by vzrostla o 31 %. Na rušení ze sítě ani na povolený kontakt by navíc nepomohl.
- **Když se to zopakuje:** zapsat čas a jestli předtím svítila světla. Po zhasnutí změřit napětí na vstupu zdroje. Kolem 38 V~ znamená, že RC člen je v pořádku, a pak postavit obvod se zpožděným zapnutím LED na straně 12 V (oddíl výše). Výrazně víc znamená povolený spoj nebo vadnou pojistku v krabičce.
