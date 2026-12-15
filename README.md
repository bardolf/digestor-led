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
| **Odpor 220 Ω, 2 W, metaloxidový** (GME) | 1–2 | 100 Ω a 150 Ω nejsou potřeba (viz níže). **Ne 0,25 W.** |

### Proč RC člen na vstupu zdroje

Interaktivní simulace: <https://claude.ai/artifact/DWTekKRZ6fz2Qa57h8zobM>. Zdroj stránky je `rc-triak.html`.

1. **Triak potřebuje proud.** Impulz do gate ho otevře, ale aby zůstal otevřený, musí jím po impulzu téct aspoň zapínací proud I<sub>L</sub>. Pak drží, dokud proud neklesne pod přídržný proud I<sub>H</sub> (typicky 5–30 mA).
2. **Malý spínaný zdroj bere proud jen kolem vrcholu sinusovky** (~70–100°), kdy síť převýší napětí jeho kondenzátoru (~300 V). Zapálí-li deska triak na začátku půlvlny krátkým pulzem, žádný proud neteče, triak se zavře a půlvlna propadne. Zdroj pak hladoví, cyklicky vypíná a LED bliká nebo vůbec nenaběhne.
3. **RC člen paralelně ke vstupu zdroje** (mezi L′ za triakem a N):
   - Při zapálení se kondenzátor nabije přes odpor. Proudová špička je ΔU/R, u 220 Ω 1,5–3 A, a trvá desítky µs, takže triak sepne vždy.
   - Potom kondenzátorem teče 50Hz proud I = 2πf·C·U: amplituda ~10 mA u 100 nF, ~22 mA u 220 nF. Ten triak podrží, než si začne brát zdroj.
   - Ve vypnutém stavu RC zkratuje svodový proud desky (snubber u triaku, optotriak), takže zdroj „naprázdno“ nebliká.
4. **Co RC nespraví:** zdroj zůstane nestmívatelný. Během zhasínání svítí naplno a v posledních ~10–15 % průběhu (α ≈ 140–160°) krátce zabliká, v simulaci ~0,1–0,3 s. Pak zhasne. Plynulé dojetí umí jen zdroj stmívatelný triakem.

### Dimenzování

- **Ztrátu v odporu určuje C, ne R.** Každé zapálení vybije do odporu ½·C·ΔU². Skok může mít až ~650 V, protože kondenzátor drží napětí minulé půlvlny opačné polarity. Simulace pro krátké pulzy do gate:

  | C | trvale zapnuto (α ≈ 5°) | během zhasínání (α = 90°) |
  |---|---|---|
  | 100 nF | ~0,05 W (ale s I<sub>H</sub> 15 mA triak nedrží) | ~1,9 W |
  | 220 nF | ~1 W | ~4,2 W |
  | 470 nF | ~3 W | ~9 W, **nepoužívat** |

  Drží-li deska gate celou půlvlnu, je ztráta pod 0,1 W.
- **R = 220 Ω**: hodnota R mění jen špičku proudu (100 Ω až ~6 A, 220 Ω do ~3 A). Typ: metaloxidový 2 W, protože musí snést pulzy kolem 500 V.
- **C:** začít s jedním odrušovačem. Když LED nenaběhne nebo blikají, dát dva paralelně.

### Zapojení

```
deska L′ ──[KS413]──┬────────────── L  TLPS-12-6  +12V ── LED ─┬─ LED
                    │                                          │
                 [220 Ω 2 W]                                   │
                    │                                          │
                 [X2 odrušovač]                                │
                    │                                          │
deska N  ──[KS413]──┴────────────── N              −  ─────────┴──────
```

- RC člen patří **paralelně ke vstupu zdroje**, nikdy přes triak: tam by naopak pouštěl proud do vypnutého světla.
- Spoj R–C zapájet, celý člen zaizolovat smršťovací bužírkou a uložit tak, aby se nedotýkal plechu, kabelů ani plastu.

## Postup výměny

1. **Odpojit digestoř ze zásuvky** (případně vypnout jistič).
2. Vyfotit zapojení svorek SHARK60 (PRI / SEC).
3. Odpojit SHARK60:
   - **PRI** jsou 2 dráty od řídicí desky (230 V~),
   - **SEC** jsou 2 dráty ke světlům.
4. Zapojit TLPS-12-6 a RC člen:
   - **vstup 230 V (L/N)** na dráty, které vedly do PRI, přes svorky KS413, do kterých jde i RC člen,
   - **výstup 12 V DC (+/−)** na dráty, které vedly ze SEC. Polarita u LED „12V AC/DC“ nevadí, mají usměrňovač.
5. Zdroj upevnit (pásek, vrut) tak, aby nebyl volně, a ověřit, že kabely jsou v příchytkách a svorky zakryté.
6. Osadit obě LED. **Piny LED neohýbat na sílu**, vedou rovnou do desky s elektronikou.
7. Zapojit digestoř a vyzkoušet rozsvícení i zhasnutí.
8. Po 10 minutách svícení digestoř **odpojit ze zásuvky** a zkontrolovat teplotu odporu. Pálí-li, zkusit menší C.

## Co když…

- **EMOS (36 mm) se nevejde:** vrátit (Alza, 14 dní) a koupit kapsli 10 × 30 mm. Ta je ovšem slabší, 100 lm.
  - Philips CorePro LEDcapsule 1-10W G4 micro
  - Ledvance LED PIN Micro 10 1 W (EAN 4058075523098)
- **LED nesvítí nebo blikají i na plný jas:** triak nejspíš nedrží. Přidat druhý odrušovač paralelně (větší C). Když nepomůže, vrátit se ke GTPC-25-12-D.
- **Při zhasínání krátce bliknou:** se zdrojem TLPS-12-6 je to očekávané, RC to neodstraní. Stmívatelné G4 LED v rozměru do ~32 mm se prakticky nevyrábí. Ledvance LED PIN Micro 30 DIM (14 × 40 mm) by byla stmívatelná, ale do této objímky je větší.
- **Odpor po 10 minutách pálí:** deska nejspíš pálí triak krátkými pulzy a C je velký. Zkusit menší C, případně odpor odsunout od plastu.
- **Návrat k původnímu stavu:** SHARK60 schovat. Varianta halogen + LED na SHARKu funguje, jen bliká při zhasínání.

## Jas

Halogen G4 20 W dává ~300 lm, EMOS 200 lm a micro kapsle 100 lm. V rozměru do ~32–36 mm silnější LED G4 nejsou.
