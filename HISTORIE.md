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

- **Snubber na desce má asi 100 nF.** Z dělení napětí vychází 97 nF (56 V na 300 nF) a 100 nF (46 V na 400 nF).
- **Zdroj naskakuje mezi 46 a 56 V~**, tedy při 65–80 V ve špičce. Rezerva se 4 kondenzátory je malá.
- **Deska budí gate krátkými pulzy.** Po zapnutí napětí na kondenzátorech přeleze 300 V, protože triak zhasíná u vrcholu sinusovky a kondenzátory drží ±325 V. Kdyby deska gate držela, měřák by ukázal 230 V.
- **Teplota odporů** po 10 minutách: 220 Ω asi 81 °C, 150 Ω asi 69 °C, dál už nerostla. Proto finálně čtyři stejné odpory, každý s čtvrtinou ztráty.
- **Rozsvícení i zhasnutí trvá 5 s.** LED svítí naplno a pak zhasnou čistě, nanejvýš s ojedinělým sotva viditelným probliknutím.

## Varianty, které se nepoužily

- **Jeden kondenzátor 470 nF** ([Faratronic CFAC](https://www.gme.cz/v/1492303/faratronic-cfac-470n-275vac-m-rm225-mkp62-foliovy-kondenzator)) místo 4× 100 nF: o něco větší rezerva proti blikání (asi 40 V místo 46 V), ale o 17 % větší ztráta a tolerance ±20 %.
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
