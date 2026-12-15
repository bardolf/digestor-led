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
| **LED zdroj 12 V 6 W IP67 TLPS-12-6** | 1 | Nestmívatelný, malý a zalitý. Zátěž 2× 1,9 W ≈ 63 % výkonu. Rozměr těla 36 × 26 × 23 mm (d × š × v), na obou koncích úchyt 10 mm s dírou Ø ~3,8 mm, celková délka s úchyty 56 mm. |
| **Odrušovač blikání LED** | 4 | Holý kondenzátor **0,1 µF X2 275 V~** (potisk „40/110/21/C“ je jen klimatická kategorie). Zapojeny všechny 4 paralelně. |
| **Páčková svorka KS413 (3×)** | 2 | Uzly L′ a N na vstupu zdroje. |
| **Páčková svorka KS412 (2×)** | 1 | Na výstup 12 V jsou potřeba 2 spoje, takže chybí ještě jedna, nebo spoj zapájet. |
| **Odpor 220 Ω / 5 W cementový, Vigan SQP** ([GME](https://www.gme.cz/v/1486838/gym-cym-rmo-220r-5w-5-keramicky-rezistor), [datasheet](https://img.gme.cz/files/eshop_data/eshop_data/2/114-025/dsh.114-025.1.pdf)) | 1 | Parametry viz Dimenzování. |
| **Odpor 150 Ω / 5 W cementový, GYM/CYM RMO** ([GME](https://www.gme.cz/v/1489799/gym-cym-rmo-150r-5w-5-keramicky-rezistor)) | 1 | V sérii s 220 Ω, rozdělí si ztrátu. |

### Výsledek zkoušky (15. 12. 2026)

**Funguje.** Zapojeno: TLPS-12-6, na jeho vstupu **4× odrušovač 0,1 µF X2 paralelně (400 nF) přes 220 Ω + 150 Ω v sérii**. LED při zapnutí svítí stabilně a po vypnutí neblikají.

Průběh zkoušek:

| Na vstupu zdroje | Zapnuto | Vypnuto | Napětí na C ve vypnutém stavu |
|---|---|---|---|
| 1× 100 nF, bez R | svítí stabilně | **LED periodicky bliká** | – |
| 2× 100 nF, bez R | svítí | bliká, beze změny | – |
| 3× 100 nF, bez R | svítí | bliká výrazně méně | 56 V~ |
| 4× 100 nF, 220 + 150 Ω | svítí | **nebliká** | 46 V~ |

Co z toho plyne:

- **Deska má přes triak snubber asi 100 nF.** Ve vypnutém stavu jím teče pár mA a zdroj si z nich nabíjel kondenzátor, naskočil a blikl. Odrušovače tvoří se snubberem kapacitní dělič: U ≈ 230 V · C<sub>snubber</sub> / (C<sub>snubber</sub> + C). Ze 3× 100 nF a 56 V vychází C<sub>snubber</sub> ≈ 100 nF; pro 4× 100 nF to dává 45 V, naměřeno 46 V. Zdroj tedy startuje někde mezi 46 a 56 V~ (65–80 V ve špičce), rezerva se 4 kusy je malá.
- **Deska budí gate krátkými pulzy**, nedrží ho celou půlvlnu. Po zapnutí napětí na kondenzátorech vyleze přes rozsah měřáku (300 V): triak zhasíná u vrcholu sinusovky a kondenzátory pak drží ±325 V, takže průběh je skoro obdélníkový s efektivní hodnotou kolem 285–300 V. Při drženém gate by měřák ukázal 230 V.
- Napětí po zapnutí roste pozvolna, během 1–2 s: deska rozsvěcuje plynule (α klesá od 180°) po dobu 5 s. LED naskočí, jakmile triak spíná dost brzy na to, aby se zdroj rozběhl.
- **Ztráta v odporech** podle simulace (snubber 100 nF, pulzy, α 5–10°) asi **2 W**. Rozdělí se podle hodnot: ~1,2 W v 220 Ω a ~0,8 W v 150 Ω. Při zhasínání (α ≈ 90°) krátce až ~5 W. Špička proudu ~0,8–1,4 A.
- **Teplota odporů:** po 5 minutách svícení 220 Ω asi 72 °C, 150 Ω o něco méně; po 10 minutách 81 °C a 69 °C. **Dál už teplota nerostla, ustálená je kolem 79–81 °C (220 Ω) a 69 °C (150 Ω).** Pro cementové odpory je to bezpečně v normě, ale v okolí nesmí být nic, co tolik nesnese: kondenzátory X2 (max. 110 °C) a páčkové svorky (typicky max. 85 °C) dát od těla odporů co nejdál a vývody odporů nechat dlouhé.
- Dva odpory místo jednoho: ztráta na hodnotě R nezávisí, takže se rozdělí na dva kusy, a pulz ~620 V při zhasínání se rozdělí na ~370 + 250 V, tedy pod limit 350 V u každého.
- **Vypnutí trvá ~5 s:** po stisku tlačítka LED svítí dál naplno a pak zhasnou. Ověřeno: deska stmívá při vypnutí i rozsvěcuje při zapnutí právě 5 s, což sedí s prodlevou zhasnutí LED. Je to doba zhasínání desky: zdroj je nestmívatelný a dokud triak spíná před ~130–150°, dostává dost energie a drží plný jas. Zkrátit by to šlo jen zdrojem stmívatelným triakem (LED by pak plynule tmavly) nebo zásahem do desky. Na konci LED zhasnou čistě, nanejvýš s ojedinělým sotva viditelným probliknutím; zpožďovací obvod tedy není potřeba.
- Zpožďovací obvod (níže) by blikání ve vypnutém stavu neřešil: bez zátěže by svodový proud mohl zdroj udržet v chodu trvale.

### Proč RC člen na vstupu zdroje

Interaktivní simulace: <https://claude.ai/artifact/DWTekKRZ6fz2Qa57h8zobM>. Zdroj stránky je `rc-triak.html`.

1. **Triak potřebuje proud.** Impulz do gate ho otevře, ale aby zůstal otevřený, musí jím po impulzu téct aspoň zapínací proud I<sub>L</sub>. Pak drží, dokud proud neklesne pod přídržný proud I<sub>H</sub> (typicky 5–30 mA).
2. **Malý spínaný zdroj bere proud jen kolem vrcholu sinusovky** (~65–95°), kdy síť převýší napětí jeho kondenzátoru (~300 V). Zapálí-li deska triak na začátku půlvlny krátkým pulzem, žádný proud neteče, triak se zavře a půlvlna propadne. Zdroj pak hladoví, cyklicky vypíná a LED bliká nebo vůbec nenaběhne.
3. **RC člen paralelně ke vstupu zdroje** (mezi L′ za triakem a N):
   - Při zapálení se kondenzátor nabije přes odpor. Proudová špička je ΔU/R, u 220 Ω 1,5–3 A, a trvá desítky µs, takže triak sepne vždy.
   - Potom kondenzátorem teče 50Hz proud I = 2πf·C·U: amplituda ~10 mA u 100 nF, ~22 mA u 220 nF. Ten triak podrží co nejdéle. Do vrcholu to často nevydrží, ale zdroj mezitím vyprázdní svůj kondenzátor níž a začne si brát dřív, takže dostane proud zhruba každou třetí půlvlnu. Rezerva je tenká: se 100 nF, nebo s triakem s I<sub>H</sub> 30 mA, to v simulaci nestačí.
   - Ve vypnutém stavu tvoří RC se snubberem desky kapacitní dělič. U této digestoře má snubber ~100 nF a na blikání stačily až 4× 100 nF (viz Výsledek zkoušky).
4. **Co RC nespraví:** zdroj zůstane nestmívatelný. Během zhasínání svítí naplno a v posledních ~15–20 % průběhu (α ≈ 145–160°) krátce zabliká, případně úplně na konci ještě jednou blikne. Pak zhasne. Plynulé dojetí umí jen zdroj stmívatelný triakem. Záblesky skryje volitelné zpožděné zapnutí (viz níže).

### Proč na hodnotě odporů nezáleží: ztrátu určuje kondenzátor

Odpor v RC členu nespálí „kolik chce“. Spálí přesně tolik energie, kolik se při každém sepnutí triaku ztratí při přebíjení kondenzátoru, a to je dáno jen kapacitou a skokem napětí.

1. Před sepnutím drží kondenzátor napětí z minulé půlvlny (až ~325 V). Když triak sepne, síť má jiné napětí, často opačné polarity. Na kondenzátoru tak vznikne skok ΔU, typicky 350–620 V.
2. Kondenzátor se na nové napětí přebije přes odpor. Proud začne na ΔU/R a klesá s časovou konstantou τ = R·C.
3. Energie, která se v odporu přemění na teplo, je

   W = ∫ i²·R dt = ½ · C · ΔU²

   a **R se z výsledku vykrátí**. Větší odpor znamená menší proud, ale delší dobu; menší odpor velký proud, ale kratší dobu. Plocha pod i²·R vyjde pokaždé stejně.
4. Sepnutí je 100 za sekundu, takže výkon je P = 100 · ½ · C · ΔU². Pro 400 nF a ΔU ≈ 330–380 V to dává ~2–3 W; simulace se snubberem desky ~2,2 W.

Z toho plyne:

- **Výkon zmenší jen menší C** (nebo menší skok, tj. deska, která drží gate). Jenže C potřebujeme velké kvůli blikání ve vypnutém stavu (musí být ~4× větší než snubber desky), takže ~2 W jsou daň za řešení.
- **Více odporů v sérii výkon nezmenší, ale rozdělí.** Všemi teče stejný proud, takže se ztráta dělí v poměru hodnot: 220 + 150 Ω → 59 % a 41 %; 4× 100 Ω → po 25 %. Čtyři stejné odpory proto hřejí každý zhruba na polovinu oproti 220 Ω v dvojici, i když dohromady spálí totéž.
- **Hodnota R má smysl jen ve dvou mezích.** Musí být mnohem větší než odpor vedení a triaku, jinak se ta energie spálí v triaku (proto C nikdy bez R). A τ = R·C musí být mnohem kratší než půlvlna (10 ms), aby se C stihl přebít: 400 Ω · 400 nF = 0,16 ms, rezerva obrovská. Uvnitř těchto mezí R mění jen špičku proudu (ΔU/R) a rozložení napětí pulzu mezi odpory.

### Dimenzování

- **Nejdřív zkusit zdroj bez RC.** Svítí-li stabilně, deska drží gate dlouho (nebo pálí sérií pulzů) a RC je jen volitelný, se ztrátou pod 0,1 W. Nesvítí-li nebo bliká, pálí triak krátkými pulzy a RC je potřeba.
- **Ztrátu v odporu určuje C, ne R.** Každé zapálení vybije do odporu ½·C·ΔU². Skok má při zhasínání až ~620 V (~690 V při +10 % v síti), protože kondenzátor drží napětí minulé půlvlny opačné polarity. Simulace pro krátké pulzy do gate:

  | C | trvale zapnuto (α ≈ 5°) | během zhasínání (α = 90°) |
  |---|---|---|
  | 100 nF | ~0,02 W, ale s I<sub>H</sub> ≥ 15 mA LED nesvítí | ~1,9 W |
  | 220 nF | ~1 W (při α 10–30° 1,2–2 W) | ~4,2 W |
  | 440–470 nF | ~3 W | ~9 W, **jen krátce při zhasínání** |

  Bez snubberu na desce a s jedním odporem 220 Ω. Skutečné zapojení (400 nF, 220 + 150 Ω, snubber 100 nF) viz Výsledek zkoušky: ~2 W trvale.

  Drží-li deska gate celou půlvlnu, je ztráta trvale pod 0,1 W a při zhasínání do ~0,5 W.
- **R:** hodnota mění jen špičku proudu (100 Ω až ~6 A, 220 Ω do ~3 A). Zvolen **220 Ω / 5 W cementový, Vigan SQP**:
  - Rozměr 22 × 9,5 × 9 mm, vývody 2× 32 mm, Ø 0,8 mm.
  - Nad 50 Ω má uvnitř metaloxidovou vrstvu („MO + SQP“): dobře snáší pulzy a má malou indukčnost. Je nehořlavý a při zkratu kondenzátoru se přepálí.
  - Max. provozní napětí **350 V**. Krátkodobé přetížení datasheet neuvádí.
  - **Plně zapnuto:** skok na odporu je ~330 V, tedy pod limitem.
  - **Zhasínání:** jen pokud deska pálí triak krátkými pulzy, skočí to až na ~620 V. Pulzy trvají desítky µs, 100× za sekundu, jen po zlomek sekundy. U cementových odporů bývá přetížení zhruba 2× provozní napětí, takže je to přijatelné, i když ne zaručené datasheetem. Pro rezervu by šlo SQP 7 W (500 V, délka 35 mm), nebo dva 5W odpory do série.
  - Při ~1 W trvale je využitý na pětinu, takže hřeje výrazně míň než 2W kus.
  - Původní alternativa byla 2× 100 Ω / 2 W metaloxid v sérii.
- **C:** potřebná kapacita je dána snubberem desky, musí být zhruba 4× větší. Tady 4× 100 nF. Kdyby odpory hřály víc, než je zdrávo, zbývá zdroj stmívatelný triakem (GTPC-25-12-D).
- **Teplo:** 1–2 W trvale v 5W odporu znamená zhruba 60–100 °C. To je u něj normální, ale nesmí se dotýkat plastu, kabelů ani plechu. Smršťovací bužírku dávat jen na spoje, ne natěsno přes tělo odporu.

### Rizika navíc

- **Napětí na triaku desky:** při zhasínání s krátkými pulzy RC zdvojí napětí, které triak blokuje, až na ~620–690 V. Triaky v deskách mívají 600–800 V. Krátkodobě to nejspíš vydrží, ale je to další důvod zkusit nejdřív bez RC.
- **Ztlumené světlo:** má-li digestoř trvale ztlumenou úroveň světla, běží α ≈ 90° pořád a odpor dostane ~4 W. Pak RC nepoužívat.
- **Rušení desky:** proudové špičky 1,5–3 A jdou 100× za sekundu přes triak a cesty desky. Kdyby po zapojení zlobila tlačítka nebo motor, RC odpojit.
- **Odrušovač:** ověřit, že je to holý kondenzátor X2. Ohmmetr má ukázat rozpojeno, nebo MΩ, pokud má vybíjecí odpor.

### Zapojení

```
deska L′ ──[KS413]──┬──────────────────────── L  TLPS-12-6  +12V ── LED ─┬─ LED
                    │                                                    │
               [220 Ω 5 W]                                               │
                    │                                                    │
               [150 Ω 5 W]                                               │
                    │                                                    │
                    ├─────┬─────┬─────┐                                  │
                  [C1]  [C2]  [C3]  [C4]   4× 0,1 µF X2 275 V~           │
                    │     │     │     │                                  │
deska N  ──[KS4xx]──┴─────┴─────┴─────┴── N              −  ─────────────┴──────
```

- RC člen patří **paralelně ke vstupu zdroje**, nikdy přes triak: tam by naopak pouštěl proud do vypnutého světla.
- Jeden sériový odpor (dvojice) pro všechny kondenzátory. **Paralelně ke vstupu zdroje odpor nikdy** (při svícení by na něm bylo 230 V).
- Do páčkové svorky jeden vodič na otvor. Uzel pod odpory má 5 vodičů a uzel N 6, takže je potřeba víc svorek (např. KS415) nebo spoje zapájet.
- Odpory nechat volně na vývodech, nesmí se dotýkat plechu, kabelů, svorek ani plastu.

## Montáž a teplo

Odpory mají na povrchu ustáleně ~80 °C (220 Ω) a ~69 °C (150 Ω), viz Výsledek zkoušky. Jsou asi o 60 °C teplejší než okolí, takže v zavřené krabičce, kde se vzduch ohřeje na 45–50 °C (a pod digestoří při vaření bývá teplo i tak), by měly 105–110 °C.

- **Vývody odporů** obalit smršťovací bužírkou (polyolefin snese 125 °C), klidně až k tělu. **Tělo odporu nepřetahovat**, zhoršilo by to chlazení.
- **Odpory nenechat volně viset na drátech.** Motor vibruje, vývody se unaví a odpor se může dotknout plechu. Upevnit tak, aby měly kolem sebe vzduch:
  - nejlépe na **keramickou (porcelánovou) svorkovnici**, která teplo snese,
  - nebo na kousek cuprextitu či univerzální desky, odpory 5–10 mm nad deskou.
- **Kondenzátory X2 (max. 110 °C) a páčkové svorky (typicky max. 85 °C)** dát od odporů co nejdál, ideálně za přepážku. Vývody odporů nechat dlouhé.
- **Nejlepší místo je původní místo trafa SHARK60.** To samo topilo ~3–4 W; odpory a TLPS dohromady topí ~3 W, tedy ne víc než dřív. Je-li to kovový prostor pod krytem, je lepší než plastová krabička. Nic nesmí sahat na plech, vše je na 230 V.
- Celé zapojení musí být **kryté proti dotyku** (kryt digestoře stačí, pokud se pod něj nedá dostat bez nářadí).
- Po finální montáži zkusit 20–30 minut svícení v zavřeném stavu, pak (po vypnutí jističe) sáhnout na svorky a kondenzátory: nemají být víc než vlažné.

### Tištěná krabička

**PETG nestačí pro dva odpory 220 + 150 Ω**: měkne kolem 75–80 °C, u odporu s 80 °C by se časem zdeformoval. **Se 4× 100 Ω (~0,5 W na kus, ~50 °C) PETG stačí**, viz Finální provedení. PLA ještě dřív (~55–60 °C). Použitelné jen tehdy, když odpory budou mimo krabičku, nebo aspoň 10–15 mm od stěn s větracími otvory nahoře i dole.

**Lepší je ASA** (měkne kolem 100 °C, ABS podobně, ASA se ale tiskne snáz a méně se kroutí). Bambu Lab X1 ji tiskne dobře, protože má uzavřenou komoru:

- Filament: Bambu ASA (nebo jiná ASA) a k ní hotový profil v Bambu Studiu.
- Podložka: Textured PEI drží ASA bez lepidla. Na hladké PEI tenká vrstva lepidla (glue stick).
- **Dvířka i horní víko zavřít.** Před tiskem nechat podložku ~10 minut nahřátou, ať se ohřeje komora. Profil sám vypne nebo ztlumí chlazení dílu; ponechat.
- Na větší plochy přidat brim (5 mm), rohy krabičky zaoblit, stěny aspoň 2 mm. Hrany se jinak mohou odlepovat.
- ASA při tisku zapáchá (styren). X1 má uhlíkový filtr, přesto tisknout ve větrané místnosti, ne v obýváku.
- Nemusí se sušit jako PETG, pokud cívka neležela dlouho otevřená.

Alternativa bez tisku: hotová elektroinstalační krabice z PC nebo ABS (např. KOPOS), odpory na keramické svorkovnici.

## Finální provedení (plán): pájená deska v krabičce z PETG

Místo páčkových svorek jedna malá pájená deska: **čtyři stejné odpory 100 Ω / 5 W v sérii** (ztráta ~2 W se rozdělí po ~0,5 W, odpory mají jen ~50 °C, takže stačí krabička z PETG), stávající **4× odrušovač 100 nF** a **vybíjecí odpor**. Zdroj TLPS zůstává mimo krabičku.

### Schéma

```
L′ z desky ─[X1]─●──────────────────────────────[X2]─ L  TLPS-12-6
                 │
            R1 [100 Ω 5 W]
            R2 [100 Ω 5 W]
            R3 [100 Ω 5 W]
            R4 [100 Ω 5 W]
                 │
                 ●──────┬─────┬─────┬──────┐
                 │      │     │     │      │
                C1     C2    C3    C4   R5 [470 kΩ]
              (4× 100 nF X2 275 V~)     R6 [470 kΩ]
                 │      │     │     │      │
N z desky ──[X1]─●──────┴─────┴─────┴──────┴────[X2]─ N  TLPS-12-6
```

X1, X2 = dvoupólové šroubovací svorkovnice do DPS. **X1 = L′** (do jedné svorky L′ z desky digestoře, do druhé L zdroje), **X2 = N** (N z desky, N zdroje). Každý vodič má svou svorku.

### Nákup v GME

| Pozice | Součástka | GME | Ks |
|---|---|---|---|
| R1–R4 | 100 Ω 5 W, GYM/CYM RMO (~22 × 10 × 10 mm) | [gme.cz/v/1494139](https://www.gme.cz/v/1494139/gym-cym-rmo-100r-5w-5-keramicky-rezistor) | 4 |
| R5, R6 | 470 kΩ 0,6 W metalizovaný, 0207 | [gme.cz/v/1493083](https://www.gme.cz/v/1493083/gym-cym-rm-470k-06w-1-0207-metalizovany-rezistor) | 2 |
| X1, X2 | svorkovnice 2pól, rozteč 5 mm, 250 V, šroubová, např. PTR AK500/2DS-5.0-V | [gme.cz/v/1496622](https://www.gme.cz/v/1496622/ptr-ak500-2ds-50-v-grey-svorkovnica-2pol-rozstup-5mm-175a-250v-vstup-90-skrutka) | 2 |
| C1–C4 | odrušovač 0,1 µF X2 275 V~ | už jsou | 4 |
| deska | univerzální plošný spoj **FR4 (sklotextit)**, rozteč 2,54 mm, nařezat na **30 × 24 děr** (76,2 × 61 mm) | | 1 |
| šrouby | samořezné 3 × 8 mm (deska), 3 × 10 mm (víko) | | 4 + 2 |

Původní 220 Ω a 150 Ω zůstanou jako rezerva.

**Kondenzátor 470 nF (Faratronic CFAC, [gme.cz/v/1492303](https://www.gme.cz/v/1492303/faratronic-cfac-470n-275vac-m-rm225-mkp62-foliovy-kondenzator)) místo 4× 100 nF:** dal by o něco víc rezervy proti blikání (~40 V místo 46 V ve vypnutém stavu), ale ztráta vzroste úměrně kapacitě o ~17 % a tolerance ±20 % (M) znamená skutečných 376–564 nF. Pro PETG krabičku proto zůstat u 4× 100 nF.

**Vybíjecí odpor R3 + R4:**

- Odrušovače vybíjecí odpor nemají. Po vypnutí jističe při rozsvíceném světle může na kondenzátoru zůstat až ~325 V, protože cestu přes desku blokuje kondenzátor snubberu.
- 2× 470 kΩ v sérii (0,6W odpor 0207 snese ~250 V, proto dva) vybije kondenzátory pod 34 V asi za 1 s (τ = 940 kΩ · 400 nF ≈ 0,38 s).
- **Ztráta** ~0,1 W, nehřeje. Na funkci vliv nemá: reaktance 400 nF je ~8 kΩ, proti tomu je 940 kΩ zanedbatelných.
- **Do té doby:** nejdřív zhasnout tlačítkem, pak vypnout jistič, a před sáhnutím změřit na kondenzátorech stejnosměrné napětí.

### Deska

- **Odstup L′ a N** na desce aspoň 5 mm, tedy nechat mezi nimi aspoň jednu prázdnou řadu. Na páskové desce (stripboard) měděné pásky mezi uzly přerušit.
- **R1–R4 zvednout ~10 mm nad desku**, vedle sebe s mezerou ~3,5 mm (rozteč 13 mm), rozteč děr pro vývody ~30 mm. Kondenzátory a svorkovnice na opačný konec desky.
- **Přívody** (L′, N, L a N zdroje) do šroubovací svorkovnice do DPS s roztečí 5 mm na 250 V~, nebo připájet a odlehčit stahovací páskou provlečenou deskou, aby tah za kabel nešel na pájené spoje.
- **Přívody odlehčit:** na kabel těsně za vstupním otvorem dát stahovací pásku, která otvorem neprojde.
- **Pojistka není potřeba:** při zkratu kondenzátoru by se odpory 400 Ω přetížily (~130 W) a cementové odpory se nehořlavě přepálí. Kondenzátory X2 navíc zpravidla selhávají rozpojením.

### Stárnutí

Kondenzátorům X2 za roky pomalu klesá kapacita. Kdyby se po čase vrátilo blikání ve vypnutém stavu, je to první známka, že kondenzátory stárnou. Pak je vyměnit. Kondenzátor by se také nikdy neměl hřát sám od sebe (ztráty má zanedbatelné, teplý může být jen od odporů). Kdyby hřál, vyměnit ho.

### Krabička (PETG)

Soubory ve složce [`krabicka/`](krabicka/):

- `krabicka.scad`: parametrický model pro OpenSCAD (rozměr desky, výšky, průměry děr nahoře v souboru),
- `krabicka-telo.stl`, `krabicka-viko.stl`: hotové díly pro Bambu Studio.

Rozměry zvenku **93 × 70 × 42 mm** včetně víka, bez úchytů a bez ničeho, co by přečnívalo (v digestoři jen volně leží).

- **Deska** 30 × 24 děr (76,2 × 61 mm) leží na 4 sloupcích 6 mm. Do rohů vyvrtat Ø 3,2 mm, 3,5 mm od okrajů, a přišroubovat samořeznými šrouby 3 × 8 mm.
- **Levá stěna:** 2 otvory Ø 7 mm pro kabely (z desky digestoře, do zdroje). Mezi stěnou a svorkovnicemi je 10 mm, aby šly vodiče ohnout do svorek.
- **Větrání:** štěrbiny v pravé stěně (pod deskou i nad ní), v delších stěnách u odporů a ve víku nad odpory. Vzduch jde zespodu kolem odporů ven víkem.
- **Víko** s osazením, 2 šrouby 3 × 10 mm do výstupků uvnitř delších stěn. Výstupky jsou nad kondenzátory (studená strana), daleko od odporů, a mají zkosený spodek, takže se tisknou bez podpěr.

Odpory vycházejí 8,4 mm od delších stěn, 10 mm od pravé stěny i od víka (OpenSCAD to při renderu vypíše).

### Deska a propojení

**LaskaKit Half Proto Breadboard se nehodí.** Má propojené sloupce po 5 dírách a napájecí lišty podél okrajů jako nepájivé pole. Sousední sloupce jsou od sebe jen ~0,7 mm mědi, což je na 230 V málo, a propojení by se muselo všude přerušovat. Navíc má jen 48 mm na výšku (4 odpory potřebují ~50 mm i s mezerami) a díry Ø 0,9 mm, do kterých se nevejdou vývody svorkovnic. Lepší je obyčejná univerzální deska s oddělenými ploškami: spoje se udělají vývody součástek, které stejně trčí dospod.

#### KiCad projekt

Ve složce [`kicad/`](kicad/) je projekt pro KiCad 10: schéma `rc-clen.kicad_sch`, deska `rc-clen.kicad_pcb` (univerzální deska 30 × 24 děr s 3D modely) a obrázky. Vše se generuje z jediné tabulky rozmístění [`kicad/layout.py`](kicad/layout.py) skriptem `kicad/build.sh`, který zároveň kontroluje, že mezi různými uzly je vždy aspoň jedna prázdná díra a že nic nevede pod hlavou šroubu.

| | |
|---|---|
| ![3D náhled](kicad/render-3d.png) | ![Schéma](kicad/schema.svg) |

**Pohled shora** (strana součástek, spoje čárkovaně):

![Deska shora](kicad/deska-shora.svg)

**Pohled zespodu** (strana pájení, **zrcadlově**, tak jak desku držíš při pájení):

![Deska zespodu](kicad/deska-zespodu.svg)

Díry jsou číslované od 0 (sloupec zleva při pohledu shora, řada zdola), levý okraj je u stěny s kabely. Všechny spoje jdou po spodní straně holým drátem nebo ohnutými vývody, **nic se nekříží** a izolovaný vodič není potřeba.

| Součástka | Díry (sloupec, řada) | Uzly |
|---|---|---|
| X2 (svorkovnice N) | (1, 9), (1, 11) | N |
| X1 (svorkovnice L′) | (1, 13), (1, 15) | L′ |
| C1–C4 100 nF X2 | (5, r) a (9, r), r = 4, 9, 14, 19 | levý N, pravý M |
| R5 470 k nastojato | (5, 11) a (7, 11) | N – střed |
| R6 470 k nastojato | (9, 12) a (7, 12) | M – střed |
| R1 100 Ω 5 W | (16, 4) a (28, 4) | M – R12 |
| R2 | (28, 9) a (16, 9) | R12 – R23 |
| R3 | (16, 14) a (28, 14) | R23 – R34 |
| R4 | (28, 19) a (16, 19) | R34 – L′ |

Postup:

1. **Desku** nařezat na 30 × 24 děr, vyvrtat rohy Ø 3,2 mm (3,5 mm od okrajů) a vyzkoušet v krabičce.
2. **Svorkovnice X1, X2** zapájet, otvory pro vodiče ke stěně (vývody mají ~1,2 mm, díru případně převrtat).
3. **Kondenzátory C1–C4** zasunout a vývody zespodu ohnout podél sloupců: levé (sloupec 5) spájet do jedné linky od řady 4 do 19 = **N**, pravé (sloupec 9) stejně = **M**. Mezery doplnit holým drátem (odstřižený vývod odporu).
4. **N do svorky:** z (5, 9) drát po řadě 9 do (1, 9), spojit (1, 9) s (1, 11).
5. **Vybíjecí odpory** R5, R6 nastojato, spodem spojit (7, 11) s (7, 12).
6. **Odpory R1–R4:** vývody ohnout na 30,5 mm (12 děr), tělo 10 mm nad deskou (při pájení podložit 10mm proužkem, pak vytáhnout). Vývody v bužírce až k tělu.
7. **Řetěz odporů** spodem: (28, 4)–(28, 9), (16, 9)–(16, 14), (28, 14)–(28, 19).
8. **M na začátek řetězu:** z (9, 4) dolů do řady 2, po řadě 2 do sloupce 16 a nahoru do (16, 4).
9. **L′ na konec řetězu:** spojit (1, 13) s (1, 15), z (1, 15) do (2, 15), po sloupci 2 nahoru do řady 21, po řadě 21 do sloupce 16 a dolů do (16, 19).
10. **Kontrola ohmmetrem:** X1 → bod M ~400 Ω (odpory), M → X2 ~940 kΩ (vybíjecí odpory), X1–X2 tedy ~940 kΩ; žádný zkrat. Údaj v MΩ může chvíli „ujíždět“, jak měřák nabíjí kondenzátory.
11. **Do svorek:** X1 ← L′ z desky digestoře a L zdroje, X2 ← N z desky a N zdroje. Kabely za otvorem stáhnout páskou proti vytržení.

Tisk z PETG: tělo dnem dolů, víko vnější plochou dolů, bez podpěr. 3–4 perimetry, výplň ~25 %. V modelu jsou naměřené rozměry: odpor 22 × 10 × 10 mm, odrušovač 13 × 6 × 12 mm.

Po sestavení: 30 minut svícení se zavřeným víkem, pak (jistič vypnout, změřit napětí na kondenzátorech) zkontrolovat, že krabička nikde nezměkla a odpory nemají víc než ~65 °C.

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
- **LED nesvítí nebo blikají i na plný jas:** triak nejspíš nedrží. Přidat RC člen. Když nepomůže, vrátit se ke GTPC-25-12-D.
- **LED bliká, i když je světlo vypnuté:** svodový proud přes snubber desky. Přidat kapacitu (odrušovače paralelně), dokud nepřestane; tady pomohlo až 4× 100 nF.
- **Při zhasínání krátce bliknou:** se zdrojem TLPS-12-6 je to očekávané a RC to neodstraní. Pomůže volitelné zpožděné zapnutí. Stmívatelné G4 LED v rozměru do ~32 mm se prakticky nevyrábí.
- **Okolí odporu měkne nebo mění barvu:** RC odpojit. Deska nejspíš pálí triak krátkými pulzy s velkým α nebo má trvale ztlumené světlo. Řešením je zdroj stmívatelný triakem.
- **Po zapojení RC zlobí deska (tlačítka, motor):** RC odpojit.
- **Návrat k původnímu stavu:** SHARK60 schovat. Varianta halogen + LED na SHARKu funguje, jen bliká při zhasínání.

## Jas

Halogen G4 20 W dává ~300 lm, EMOS 200 lm a micro kapsle 100 lm. V rozměru do ~32–36 mm silnější LED G4 nejsou.
