# Digestoř Amica OKC 951S – přechod na LED osvětlení

## Výchozí stav

- Digestoř: **Amica OKC 951S** (2012), motor 200 W, osvětlení **2× 20 W**.
- Žárovky: halogenové kapsle **G4, 12 V, 20 W**, Ø ~9,5 mm, délka ~25 mm bez pinů / ~32 mm s piny.
- Objímka: rámeček pro bodové osvětlení G4 se skleněným reflektorem (podobný [tomuto](https://www.led-svetla.com/ramecek-pro-bodove-osvetleni-s-patici-g4-matny-chrom-1636cz/)). Místa je málo, halogen jde dovnitř jen s mírně ohnutými piny.
- Napájení světel: elektronický transformátor **TCI SHARK60 V.2** (cod. 119677).
  - PRI 220–240 V~, SEC 11,5 V~, **zátěž 10–60 W**.
  - „Dimmable by trailing or leading edge dimmer“.
  - Je v malé krabičce, 2 dráty PRI (230 V z řídicí desky) a 2 dráty SEC (ke světlům).
- Řídicí deska (velká krabice) spíná a stmívá světla. Při vypnutí plynule zhasíná, nejspíš triakem (fázové řízení na primáru SHARKu).

## Problém

| Osazení | Výsledek |
|---|---|
| 2× halogen | OK |
| 2× LED | **nesvítí vůbec** |
| 1× halogen + 1× LED | svítí, ale LED při plynulém zhasínání „psychedelicky“ bliká |

## Příčina

1. **Minimální zátěž SHARK60 je 10 W.** Dvě LED po ~2 W ji nesplní, oscilátor elektronického trafa se nerozběhne a na výstupu je 0 V. Proto se na sekundáru bez halogenu nedalo nic naměřit. Když trafo běží, je výstup VF (desítky kHz) a běžný multimetr ho stejně neměří správně.
2. **Stmívání z řídicí desky** (fázové řízení) nestmívatelným LED nevyhovuje. Jejich interní budič při poklesu napětí cykluje, proto blikají.

Zavrhnuté varianty:
- **Odpor jako umělá zátěž:** topí (~10 W trvale v digestoři).
- **Kondenzátor na výstupu trafa:** elektronické trafo nesnáší kapacitní zátěž.
- **LED zdroj 25 W s ponechaným halogenem:** proudový ráz studeného vlákna a provoz blízko maxima.

## Řešení

SHARK60 vyměnit za **LED zdroj 12 V DC stmívatelný triakem** (nulová minimální zátěž, zvládá fázové stmívání z desky) a osadit 2× LED G4.

### Objednáno

| Díl | Kde | Cena | Poznámka |
|---|---|---|---|
| **GLP GTPC-25-12-D**, zdroj stmívatelný TRIAC, 12 V / 25 W | [spinanyzdroj.cz](https://www.spinanyzdroj.cz/GTPC-25-12-D-Zdroj-stmivatelny-TRIAC-12V-25W-d468.htm) | ~278 Kč | Datasheet nenalezen: rozměry, minimální zátěž a typ hrany neověřeny. |
| **EMOS Classic JC G4 1,9 W, 200 lm**, 12 V, 2 ks | [alza.cz](https://www.alza.cz/emos-led-zarovka-classic-g4?dq=9843870) | – | Rozměr ~Ø 10 × 36 mm (podle mall.hr), nestmívatelná. |

25 W je maximum zdroje, ne spotřeba. Odběr je jen to, co vezmou LED (~4 W), plus ztráty naprázdno.

## Změna plánu (prosinec 2026): malý zdroj + RC člen

GTPC-25-12-D dorazil, ale je na volné místo příliš velký a připojování kabelů má nešikovné. Zůstává v šuplíku jako rezerva. Místo něj:

| Díl | Ks | Poznámka |
|---|---|---|
| **LED zdroj 12 V 6 W IP67 TLPS-12-6** | 1 | Nestmívatelný, malý a zalitý. Zátěž 2× 1,9 W ≈ 63 % výkonu. |
| **Odrušovač blikání LED** | 4 | Kondenzátor X2, hodnotu přečíst z potisku: 104 = 100 nF, 224 = 220 nF. Musí být X2 a 275 V~. |
| **Páčková svorka KS413 (3×)** | 2 | Uzly L′ a N na vstupu zdroje. |
| **Páčková svorka KS412 (2×)** | 1 | Na výstup 12 V jsou potřeba 2 spoje, takže chybí ještě jedna, nebo spoj zapájet. |
| **Odpor 220 Ω / 5 W cementový, Vigan SQP** ([GME](https://www.gme.cz/v/1486838/gym-cym-rmo-220r-5w-5-keramicky-rezistor), [datasheet](https://img.gme.cz/files/eshop_data/eshop_data/2/114-025/dsh.114-025.1.pdf)) | 1 | Zvolen místo 2× 100 Ω / 2 W. Parametry viz Dimenzování. |

### Proč RC člen na vstupu zdroje

Interaktivní simulace: <https://claude.ai/artifact/DWTekKRZ6fz2Qa57h8zobM>. Zdroj stránky je `rc-triak.html`.

1. **Triak potřebuje proud.** Impulz do gate ho otevře, ale aby zůstal otevřený, musí jím po impulzu téct aspoň zapínací proud I<sub>L</sub>. Pak drží, dokud proud neklesne pod přídržný proud I<sub>H</sub> (typicky 5–30 mA).
2. **Malý spínaný zdroj bere proud jen kolem vrcholu sinusovky** (~65–95°), kdy síť převýší napětí jeho kondenzátoru (~300 V). Zapálí-li deska triak na začátku půlvlny krátkým pulzem, žádný proud neteče, triak se zavře a půlvlna propadne. Zdroj pak hladoví, cyklicky vypíná a LED bliká nebo vůbec nenaběhne.
3. **RC člen paralelně ke vstupu zdroje** (mezi L′ za triakem a N):
   - Při zapálení se kondenzátor nabije přes odpor. Proudová špička je ΔU/R, u 220 Ω 1,5–3 A, a trvá desítky µs, takže triak sepne vždy.
   - Potom kondenzátorem teče 50Hz proud I = 2πf·C·U: amplituda ~10 mA u 100 nF, ~22 mA u 220 nF. Ten triak podrží co nejdéle. Do vrcholu to často nevydrží, ale zdroj mezitím vyprázdní svůj kondenzátor níž a začne si brát dřív, takže dostane proud zhruba každou třetí půlvlnu. Rezerva je tenká: se 100 nF, nebo s triakem s I<sub>H</sub> 30 mA, to v simulaci nestačí.
   - Ve vypnutém stavu tvoří RC se snubberem desky (pokud ho deska má) kapacitní dělič. U snubberu 47 nF zbude na zdroji ~57 V a zdroj „naprázdno“ nenaskočí.
4. **Co RC nespraví:** zdroj zůstane nestmívatelný. Během zhasínání svítí naplno a v posledních ~15–20 % průběhu (α ≈ 145–160°) krátce zabliká, případně úplně na konci ještě jednou blikne. Pak zhasne. Plynulé dojetí umí jen zdroj stmívatelný triakem. Záblesky skryje volitelné zpožděné zapnutí (viz níže).

### Dimenzování

- **Nejdřív zkusit zdroj bez RC.** Svítí-li stabilně, deska drží gate dlouho (nebo pálí sérií pulzů) a RC je jen volitelný, se ztrátou pod 0,1 W. Nesvítí-li nebo bliká, pálí triak krátkými pulzy a RC je potřeba.
- **Ztrátu v odporu určuje C, ne R.** Každé zapálení vybije do odporu ½·C·ΔU². Skok má při zhasínání až ~620 V (~690 V při +10 % v síti), protože kondenzátor drží napětí minulé půlvlny opačné polarity. Simulace pro krátké pulzy do gate:

  | C | trvale zapnuto (α ≈ 5°) | během zhasínání (α = 90°) |
  |---|---|---|
  | 100 nF | ~0,02 W, ale s I<sub>H</sub> ≥ 15 mA LED nesvítí | ~1,9 W |
  | 220 nF | ~1 W (při α 10–30° 1,2–2 W) | ~4,2 W |
  | 440–470 nF | ~3 W | ~9 W, **nepoužívat** |

  Drží-li deska gate celou půlvlnu, je ztráta trvale pod 0,1 W a při zhasínání do ~0,5 W.
- **R:** hodnota mění jen špičku proudu (100 Ω až ~6 A, 220 Ω do ~3 A). Zvolen **220 Ω / 5 W cementový, Vigan SQP**:
  - Rozměr 22 × 9,5 × 9 mm, vývody 2× 32 mm, Ø 0,8 mm.
  - Nad 50 Ω má uvnitř metaloxidovou vrstvu („MO + SQP“): dobře snáší pulzy a má malou indukčnost. Je nehořlavý a při zkratu kondenzátoru se přepálí.
  - Max. provozní napětí **350 V**. Krátkodobé přetížení datasheet neuvádí.
  - **Plně zapnuto:** skok na odporu je ~330 V, tedy pod limitem.
  - **Zhasínání:** jen pokud deska pálí triak krátkými pulzy, skočí to až na ~620 V. Pulzy trvají desítky µs, 100× za sekundu, jen po zlomek sekundy. U cementových odporů bývá přetížení zhruba 2× provozní napětí, takže je to přijatelné, i když ne zaručené datasheetem. Pro rezervu by šlo SQP 7 W (500 V, délka 35 mm), nebo dva 5W odpory do série.
  - Při ~1 W trvale je využitý na pětinu, takže hřeje výrazně míň než 2W kus.
  - Původní alternativa byla 2× 100 Ω / 2 W metaloxid v sérii.
- **C:** začít s jedním odrušovačem. Dva paralelně **jen u 104 (100 nF)**. U 224 by to bylo 440 nF. Když nestačí 220 nF, zbývá zdroj stmívatelný triakem (GTPC-25-12-D).
- **Teplo:** 1–2 W trvale v 5W odporu znamená zhruba 60–100 °C. To je u něj normální, ale nesmí se dotýkat plastu, kabelů ani plechu. Smršťovací bužírku dávat jen na spoje, ne natěsno přes tělo odporu.

### Rizika navíc

- **Napětí na triaku desky:** při zhasínání s krátkými pulzy RC zdvojí napětí, které triak blokuje, až na ~620–690 V. Triaky v deskách mívají 600–800 V. Krátkodobě to nejspíš vydrží, ale je to další důvod zkusit nejdřív bez RC.
- **Ztlumené světlo:** má-li digestoř trvale ztlumenou úroveň světla, běží α ≈ 90° pořád a odpor dostane ~4 W. Pak RC nepoužívat.
- **Rušení desky:** proudové špičky 1,5–3 A jdou 100× za sekundu přes triak a cesty desky. Kdyby po zapojení zlobila tlačítka nebo motor, RC odpojit.
- **Odrušovač:** ověřit, že je to holý kondenzátor X2. Ohmmetr má ukázat rozpojeno, nebo MΩ, pokud má vybíjecí odpor.

### Zapojení

```
deska L′ ──[KS413]──┬────────────── L  TLPS-12-6  +12V ── LED ─┬─ LED
                    │                                          │
                 [220 Ω 5 W]                                   │
                    │                                          │
                 [X2 odrušovač]                                │
                    │                                          │
deska N  ──[KS413]──┴────────────── N              −  ─────────┴──────
```

- RC člen patří **paralelně ke vstupu zdroje**, nikdy přes triak: tam by naopak pouštěl proud do vypnutého světla.
- Spoj R–C zapájet, izolovat bužírkou jen spoje a člen uložit tak, aby se nedotýkal plechu, kabelů ani plastu.

## Postup výměny

1. **Odpojit digestoř ze zásuvky** (případně vypnout jistič).
2. Vyfotit zapojení svorek SHARK60 (PRI / SEC).
3. Odpojit SHARK60:
   - **PRI** jsou 2 dráty od řídicí desky (230 V~),
   - **SEC** jsou 2 dráty ke světlům.
4. Zapojit TLPS-12-6 **zatím bez RC**:
   - **vstup 230 V (L/N)** na dráty, které vedly do PRI, přes svorky KS413,
   - **výstup 12 V DC (+/−)** na dráty, které vedly ze SEC. Polarita u LED „12V AC/DC“ nevadí, mají usměrňovač.
5. Zdroj upevnit (pásek, vrut) tak, aby nebyl volně, a ověřit, že kabely jsou v příchytkách a svorky zakryté.
6. Osadit obě LED. **Piny LED neohýbat na sílu**, vedou rovnou do desky s elektronikou.
7. Zapojit digestoř a vyzkoušet rozsvícení, delší svícení i zhasnutí.
   - **Svítí stabilně:** RC není potřeba. Případné blikání na konci zhasínání nebo záblesky po vypnutí řeší volitelný krok níže.
   - **Nesvítí nebo bliká:** digestoř odpojit a přidat RC člen do svorek KS413 (viz Zapojení).
8. S RC: po 10 minutách svícení digestoř **odpojit ze zásuvky** a zkontrolovat okolí odporu. Odpor bude horký, to je v pořádku. Nic kolem ale nesmí měknout ani měnit barvu.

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

## Co když…

- **EMOS (36 mm) se nevejde:** vrátit (Alza, 14 dní) a koupit kapsli 10 × 30 mm. Ta je ovšem slabší, 100 lm.
  - Philips CorePro LEDcapsule 1-10W G4 micro
  - Ledvance LED PIN Micro 10 1 W (EAN 4058075523098)
- **LED nesvítí nebo blikají i na plný jas:** triak nejspíš nedrží. Přidat RC člen. Je-li odrušovač 104, lze dát dva paralelně. Když nepomůže, vrátit se ke GTPC-25-12-D.
- **Při zhasínání krátce bliknou:** se zdrojem TLPS-12-6 je to očekávané a RC to neodstraní. Pomůže volitelné zpožděné zapnutí. Stmívatelné G4 LED v rozměru do ~32 mm se prakticky nevyrábí.
- **Okolí odporu měkne nebo mění barvu:** RC odpojit. Deska nejspíš pálí triak krátkými pulzy s velkým α nebo má trvale ztlumené světlo. Řešením je zdroj stmívatelný triakem.
- **Po zapojení RC zlobí deska (tlačítka, motor):** RC odpojit.
- **Návrat k původnímu stavu:** SHARK60 schovat. Varianta halogen + LED na SHARKu funguje, jen bliká při zhasínání.

## Jas

Halogen G4 20 W dává ~300 lm, EMOS 200 lm a micro kapsle 100 lm. V rozměru do ~32–36 mm silnější LED G4 nejsou.
