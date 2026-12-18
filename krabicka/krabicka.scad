// Krabička pro RC člen (4× 100 Ω 5 W, 390 + 100 nF X2, pojistka 5 × 20, 2× 470 kΩ, 2× svorkovnice 5 mm)
// Materiál: PETG. Rozmístění součástek odpovídá ../kicad/layout.py. Místo v digestoři: nejvýš 90 × 70 mm.
// Render: openscad -D 'part="telo"' -o krabicka-telo.stl krabicka.scad
// part = "telo" | "viko" | "nahled" | "zavrena" | "kolize" | "kolize-viko" (kolize = průniky, mají být prázdné)
// Vše najednou (STL, kontrola, náhled do README): ./build.sh

part = "nahled";
barva = "#6f8fb5";        // jen pro náhled
barva_vika = "#8aa8cc";

g = 2.54;          // rozteč děr univerzální desky

// --- deska (univerzální plošný spoj, nařezat po řadách děr) ---
cols = 28;
rows = 22;
board_x = cols*g;  // 71,12 mm
board_y = rows*g;  // 55,88 mm
board_t = 1.5;
mount   = [[1, 1], [26, 1], [1, 20], [26, 20]];   // montážní díry přímo v dírách rastru (převrtat na Ø 3,2)
board_hole = 3.2;

// --- krabička ---
clr      = 2;      // vůle kolem desky vpravo
clr_y    = 3;      // vůle u delších stěn, odpory od nich asi 7 mm
clr_left = 10;     // vlevo víc místa, aby šly kabely ohnout do svorek
wall     = 2.4;
floor_t  = 2.4;
standoff = 6;      // výška sloupků pod deskou
above    = 20;     // nad deskou: odpor 5 mm nad deskou + 10 mm tělo + 5 mm vzduch
lid_t    = 2.4;
lip_h    = 3;      // osazení víka, které zapadne dovnitř
lip_w    = 1.6;
lip_clr  = 0.3;

pilot    = 2.5;    // předvrt pro samořezný šroub 3 mm
clear3   = 3.4;    // průchozí díra pro šroub 3 mm
boss_d   = 7;      // výstupek pro šroub víka (v rozích u stěny s kabely, mimo desku)
boss_l   = 12;     // délka výstupku (šroub 3 × 10)
cable_d  = 7;      // průchodky kabelů

// jazýčky víka, zapadnou do štěrbin v pravé stěně
tab_w = 8;         // šířka
tab_h = 7;         // délka pod víko
nub   = 1.6;       // o kolik zub přečnívá do stěny
nub_h = 2;         // výška zubu

// --- součástky; polohy v děrách desky ---
res    = [22, 10, 10];          // odpor 5 W naležato (d × š × v), naměřeno
res_z  = 5;                     // výška odporu nad deskou
res_r  = [3, 8, 13, 18];        // řady odporů R4, R3, R2, R1
res_c  = [14, 25];              // sloupce vývodů
res_x  = 19.5;                  // střed odporu
cap    = [7, 26.5, 17];         // C1 odrušovač 0,47 µF X2, rozteč 22,5 mm (rozměr s rezervou)
cap_p  = [9, 7.5];              // střed C1 (vývody v řadách 3 a 12)
cap2   = [13.5, 6.5, 12.5];     // C2 odrušovač 100 nF X2 naležato podél řady, rozteč 10 mm (naměřeno 13 × 6 × 12, s rezervou)
cap2_p = [9, 15];               // střed C2 (vývody ve sloupcích 7 a 11)
fuse   = [9.4, 24.4, 16];       // držák pojistky PTF78 s krytem BS232 (bez krytu 11,5 mm, výška krytu odhad)
fuse_p = [5, 7.5];
term_r = [5, 9];                // středy svorkovnic X2 (N) a X1 (L′)
rb_p   = [[12, 5], [12, 9]];    // těla R5 a R6 (nastojato)
// vývody a ohyby spojů zespodu (viz LINKS v layout.py), pro kontrolu se sloupky
spoje  = [[1,8],[1,10],[3,10],[3,12],[5,12],[5,3],[5,1],[14,1],[14,3],[1,4],[1,6],[7,6],[7,3],[12,3],[7,15],[9,12],[12,12],
          [12,9],[12,18],[14,18],[11,15],[12,15],[12,5],[12,7],[25,13],[25,18],[14,8],[14,13],[25,3],[25,8]];

inner_x = board_x + clr + clr_left;
inner_y = board_y + 2*clr_y;
inner_h = standoff + board_t + above;
outer_x = inner_x + 2*wall;
outer_y = inner_y + 2*wall;
outer_h = floor_t + inner_h;

bx = wall + clr_left;         // levý dolní roh desky
by = wall + clr_y;
board_z = floor_t + standoff; // spodní hrana desky
top = board_z + board_t;      // horní plocha desky

$fn = 40;

function hx(i) = bx + g/2 + i*g;          // střed díry č. i (od 0)
function hy(j) = by + g/2 + j*g;
function board_holes() = [for (m = mount) [hx(m[0]), hy(m[1])]];
function cable_y() = [hy(4.5), hy(9.5)];  // naproti svorkovnicím: kabely: z desky digestoře / do TLPS
function lid_y() = [wall + boss_d/2, outer_y - wall - boss_d/2];
function tab_y() = [outer_y/2 - 12, outer_y/2 + 12];
lid_x = wall + boss_d/2;
vent_h = outer_h - tab_h - 0.3 - 2.5 - (top + 2);   // štěrbiny končí 2,5 mm pod otvory pro jazýčky

// ---------- tělo ----------
module boss() {
    // výstupek v rohu, spodek zkosený do rohu, tiskne se bez podpor
    hull() {
        translate([lid_x, wall + boss_d/2, outer_h - boss_l]) cylinder(d = boss_d, h = boss_l);
        translate([wall - 0.01, wall - 0.01, outer_h - boss_l]) cube([boss_d/2, boss_d/2, boss_l]);
        translate([wall - 0.01, wall - 0.01, outer_h - boss_l - boss_d - 2]) cube([0.01, 0.01, 1]);
    }
}

module telo() {
    difference() {
        union() {
            difference() {
                cube([outer_x, outer_y, outer_h]);
                translate([wall, wall, floor_t]) cube([inner_x, inner_y, outer_h]);
            }
            for (p = board_holes())
                translate([p[0], p[1], floor_t - 0.01]) cylinder(d = 7, h = standoff + 0.01);
            boss();
            translate([0, outer_y, 0]) mirror([0, 1, 0]) boss();
        }
        for (p = board_holes())
            translate([p[0], p[1], floor_t - 1]) cylinder(d = pilot, h = standoff + 2);   // 1 mm do dna, aby se šroub 3 × 8 neopřel
        for (y = lid_y())
            translate([lid_x, y, outer_h - boss_l + 1]) cylinder(d = pilot, h = boss_l);
        // průchodky kabelů v levé stěně (u svorkovnic)
        for (y = cable_y())
            translate([-1, y, top + 6]) rotate([0, 90, 0]) cylinder(d = cable_d, h = wall + 2);
        // štěrbiny pro jazýčky víka
        for (y = tab_y())
            translate([outer_x - wall - 1, y - tab_w/2 - 0.4, outer_h - tab_h - 0.3]) cube([wall + 2, tab_w + 0.8, nub_h + 1.8]);
        // větrání: pravá stěna pod deskou i nad ní, proti mezerám mezi odpory a kolem nich
        for (r = [0.6, 5.5, 10.5, 15.5, 20.4]) {
            translate([outer_x - wall - 1, hy(r) - 2, floor_t + 1]) cube([wall + 2, 4, standoff - 2]);
            translate([outer_x - wall - 1, hy(r) - 2, top + 2]) cube([wall + 2, 4, vent_h]);
        }
        // větrání: delší stěny podél krajních odporů (přívod vzduchu)
        for (i = [0:4], y = [-1, outer_y - wall - 1])
            translate([hx(15) + i*6, y, top + 1]) cube([3, wall + 2, 11]);
    }
}

// ---------- víko (tiskne se vnější plochou dolů) ----------
module viko() {
    difference() {
        union() {
            cube([outer_x, outer_y, lid_t]);
            translate([wall + lip_clr, wall + lip_clr, lid_t - 0.01])
                difference() {
                    cube([inner_x - 2*lip_clr, inner_y - 2*lip_clr, lip_h]);
                    translate([lip_w, lip_w, -1]) cube([inner_x - 2*lip_clr - 2*lip_w, inner_y - 2*lip_clr - 2*lip_w, lip_h + 2]);
                }
            // jazýčky se zubem (zub zkosený 45°, tiskne se bez podpor)
            for (y = tab_y()) translate([outer_x - wall - lip_clr - lip_w, y - tab_w/2, lid_t - 0.01]) {
                cube([lip_w, tab_w, tab_h]);
                hull() {
                    translate([0, 0, tab_h - nub_h - nub + 0.3]) cube([lip_w, tab_w, nub_h + nub - 0.3]);
                    translate([0, 0, tab_h - nub_h + 0.6]) cube([lip_w + nub + lip_clr, tab_w, nub_h - 0.9]);
                }
            }
        }
        for (y = lid_y()) {
            translate([lid_x, y, -1]) cylinder(d = clear3, h = lid_t + 2);
            // výřez osazení u výstupku
            translate([wall - 0.5, y - boss_d/2 - 0.6, lid_t - 0.02]) cube([boss_d + 1.1, boss_d + 1.2, lip_h + 1]);
        }
        // větrání nad odpory
        for (i = [0:5])
            translate([hx(14.6) + i*5, by + 4, -1]) cube([2.5, board_y - 8, lid_t + 2]);
    }
}
module viko_nasazene() translate([0, outer_y, outer_h + lid_t]) rotate([180, 0, 0]) viko();

// ---------- součástky ----------
module deska() {
    translate([bx, by, board_z]) difference() {
        cube([board_x, board_y, board_t]);
        for (p = board_holes()) translate([p[0] - bx, p[1] - by, -1]) cylinder(d = board_hole, h = 4);
    }
}
module soucastky() {
    color("darkgoldenrod") deska();
    for (r = res_r) {
        color("white") translate([hx(res_x) - res[0]/2, hy(r) - res[1]/2, top + res_z]) cube(res);
        color("silver") for (c = res_c) translate([hx(c), hy(r), top]) cylinder(d = 0.8, h = res_z + res[2]/2);
    }
    color("gold") translate([hx(cap_p[0]) - cap[0]/2, hy(cap_p[1]) - cap[1]/2, top]) cube(cap);
    color("gold") translate([hx(cap2_p[0]) - cap2[0]/2, hy(cap2_p[1]) - cap2[1]/2, top]) cube(cap2);
    color("yellowgreen") translate([hx(fuse_p[0]) - fuse[0]/2, hy(fuse_p[1]) - fuse[1]/2, top]) cube(fuse);
    for (p = rb_p)
        color("tan") translate([hx(p[0]), hy(p[1]), top + 1]) cylinder(d = 2.5, h = 8);
    for (r = term_r)
        color("seagreen") translate([bx - 0.8, hy(r) - 5.1, top]) cube([8.4, 10.2, 14]);
    // spoje zespodu: pájený bod Ø 3 mm, 3 mm pod desku
    for (s = spoje) color("silver") translate([hx(s[0]), hy(s[1]), board_z - 3]) cylinder(d = 3, h = 3);
    // hlavy šroubů desky
    for (p = board_holes()) color("gray") translate([p[0], p[1], top]) cylinder(d = 6, h = 2.4);
}

if (part == "telo") telo();
else if (part == "viko") viko();
else if (part == "kolize") intersection() {
    union() { telo(); viko_nasazene(); }
    // o 0,05 mm nad sloupky, ať se nepočítá dosednutí desky
    translate([0, 0, 0.05]) soucastky();
}
else if (part == "kolize-viko") intersection() { telo(); translate([0, 0, 0.05]) viko_nasazene(); }
else if (part == "zavrena") { color(barva) telo(); color(barva_vika) viko_nasazene(); }
else {
    color(barva) telo();
    soucastky();
    translate([0, 0, 40]) color(barva_vika) viko_nasazene();
}

// kontrola odstupů
echo(str("krabicka zvenku: ", outer_x, " x ", outer_y, " x ", outer_h + lid_t, " mm (s vikem)"));
echo(str("odpor-stena Y: ", hy(res_r[0]) - res[1]/2 - wall, " / ", outer_y - wall - hy(res_r[3]) - res[1]/2, " mm"));
echo(str("odpor-stena X: ", outer_x - wall - hx(res_x) - res[0]/2, " mm; odpor-viko: ", outer_h - (top + res_z + res[2]), " mm"));
echo(str("mezera mezi odpory: ", (res_r[1] - res_r[0])*g - res[1], " mm; C1-C2 (Y): ", hy(cap2_p[1]) - cap2[1]/2 - hy(cap_p[1]) - cap[1]/2, " mm; C1-R5/R6: ", hx(rb_p[0][0]) - 1.25 - hx(cap_p[0]) - cap[0]/2, " mm; R5/R6-odpory: ", hx(res_x) - res[0]/2 - hx(rb_p[0][0]) - 1.25, " mm; C2-odpory: ", hx(res_x) - res[0]/2 - hx(cap2_p[0]) - cap2[0]/2, " mm"));
echo(str("pojistka-viko: ", outer_h - (top + fuse[2]), " mm; kondenzator-viko: ", outer_h - (top + cap[2]), " mm; svorkovnice-pojistka: ", hx(fuse_p[0]) - fuse[0]/2 - (bx + 7.6), " mm; pojistka-kondenzator: ", hx(cap_p[0]) - cap[0]/2 - hx(fuse_p[0]) - fuse[0]/2, " mm"));
echo(str("vystupek-deska (X): ", bx - 0.8 - (lid_x + boss_d/2), " mm; stena-svorkovnice: ", bx - 0.8 - wall, " mm"));
