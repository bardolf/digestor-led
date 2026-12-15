// Krabička pro RC člen (4× 100 Ω 5 W, 4× 100 nF X2, 2× 470 kΩ, 2× svorkovnice 5 mm)
// Materiál: PETG. Odpory musí být ~10 mm od stěn a víka (při renderu se vypíše).
// Render: openscad -D 'part="telo"' -o krabicka-telo.stl krabicka.scad   (part = "telo" | "viko" | "nahled")

part = "nahled";

g = 2.54;          // rozteč děr univerzální desky

// --- deska (univerzální plošný spoj, nařezat po řadách děr) ---
board_x = 30*g;    // 76,2 mm = 30 děr
board_y = 24*g;    // 60,96 mm = 24 děr
board_t = 1.6;
hole_in = 3.5;     // střed montážní díry od okraje desky (vyvrtat Ø 3,2)
board_hole = 3.2;

// --- krabička ---
clr      = 2;      // vůle kolem desky
clr_left = 10;     // vlevo víc místa, aby šly kabely ohnout do svorek
wall     = 2.4;
floor_t  = 2.4;
standoff = 6;      // výška sloupků pod deskou
above    = 30;     // místo nad deskou: odpor 10 mm nad deskou + 10 mm tělo + 10 mm vzduch
lid_t    = 2.4;
lip_h    = 3;      // osazení víka, které zapadne dovnitř
lip_w    = 1.6;
lip_clr  = 0.3;

pilot    = 2.5;    // předvrt pro samořezný šroub 3 mm
clear3   = 3.4;    // průchozí díra pro šroub 3 mm
boss_d   = 7;      // výstupek pro šroub víka
boss_l   = 14;     // délka výstupku (šroub 3 × 10)
cable_d  = 7;      // průchodky kabelů

// --- součástky (náhled a kontrola odstupů); polohy v děrách desky ---
res   = [22, 10, 10];   // odpor 5 W (d × š × v), naměřeno
res_z = 10;             // výška odporu nad deskou
res_p = 5;              // rozteč odporů: 5 děr = 12,7 mm
res_x = 16;             // levý vývod odporu v díře č. 16, pravý v č. 28 (12 děr = 30,5 mm)
cap   = [13, 6, 12];    // odrušovač 100 nF X2, naměřeno, vývody 4 díry (10,16 mm)
cap_p = 5;              // rozteč kondenzátorů: 5 děr
cap_x = 5;              // levý vývod kondenzátorů v díře č. 5 (viz kicad/layout.py)
bl_x  = 12;             // (nepoužito)

inner_x = board_x + clr + clr_left;
inner_y = board_y + 2*clr;
inner_h = standoff + board_t + above;
outer_x = inner_x + 2*wall;
outer_y = inner_y + 2*wall;
outer_h = floor_t + inner_h;

bx = wall + clr_left;         // levý dolní roh desky
by = wall + clr;
board_z = floor_t + standoff; // spodní hrana desky
top = board_z + board_t;      // horní plocha desky

$fn = 40;

function hx(i) = bx + g/2 + i*g;          // střed díry č. i (od 0)
function hy(j) = by + g/2 + j*g;
function board_holes() = [
    [bx + hole_in,           by + hole_in],
    [bx + board_x - hole_in, by + hole_in],
    [bx + hole_in,           by + board_y - hole_in],
    [bx + board_x - hole_in, by + board_y - hole_in]];
function cable_y() = [hy(7), hy(17)];   // kabely: z desky digestoře / do TLPS
function term_y() = [hy(10), hy(14)];   // středy svorkovnic X2 (N, vývody 9 a 11) a X1 (L′, 13 a 15)
res_y0 = (24 - 1 - 3*res_p)/2;            // řady odporů symetricky
boss_x = hx(cap_x + 2);                   // šrouby víka nad kondenzátory (studená strana)

// ---------- tělo ----------
module boss() {
    // výstupek visí ze stěny, spodek zkosený 45°, tiskne se bez podpor
    hull() {
        translate([0, wall + boss_d/2, outer_h - boss_l]) cylinder(d = boss_d, h = boss_l);
        translate([-boss_d/2, wall - 0.01, outer_h - boss_l - boss_d]) cube([boss_d, 0.01, boss_l + boss_d]);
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
            translate([boss_x, 0, 0]) boss();
            translate([boss_x, outer_y, 0]) mirror([0, 1, 0]) boss();
        }
        for (p = board_holes())
            translate([p[0], p[1], floor_t]) cylinder(d = pilot, h = standoff + 1);
        for (s = [0, 1])
            translate([boss_x, s ? outer_y - wall - boss_d/2 : wall + boss_d/2, outer_h - boss_l + 1]) cylinder(d = pilot, h = boss_l);
        // průchodky kabelů v levé stěně (u svorkovnic)
        for (y = cable_y())
            translate([-1, y, top + 6]) rotate([0, 90, 0]) cylinder(d = cable_d, h = wall + 2);
        // větrání: pravá stěna pod deskou i nad ní
        for (i = [0:4]) {
            translate([outer_x - wall - 1, wall + 8 + i*12, floor_t + 1]) cube([wall + 2, 4, standoff - 2]);
            translate([outer_x - wall - 1, wall + 8 + i*12, top + 2]) cube([wall + 2, 4, 12]);
        }
        // větrání: delší stěny u odporů
        for (i = [0:3], s = [0, 1])
            translate([hx(res_x) + 6 + i*6, s ? outer_y - wall - 1 : -1, top + 3]) cube([3, wall + 2, 10]);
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
        }
        for (s = [0, 1]) {
            translate([boss_x, s ? outer_y - wall - boss_d/2 : wall + boss_d/2, -1]) cylinder(d = clear3, h = lid_t + 2);
            // výřez osazení u výstupku
            translate([boss_x - boss_d/2 - 0.5, s ? outer_y - wall - boss_d - 0.5 : wall - 0.5, lid_t - 0.02]) cube([boss_d + 1, boss_d + 1, lip_h + 1]);
        }
        // větrání nad odpory
        for (i = [0:5])
            translate([hx(res_x) + 5 + i*5, by + 9, -1]) cube([2.5, board_y - 18, lid_t + 2]);
    }
}

// ---------- náhled se součástkami ----------
module soucastky() {
    color("darkgoldenrod") translate([bx, by, board_z]) difference() {
        cube([board_x, board_y, board_t]);
        for (p = board_holes()) translate([p[0] - bx, p[1] - by, -1]) cylinder(d = board_hole, h = 4);
    }
    for (i = [0:3])
        color("white") translate([(hx(res_x) + hx(res_x + 12))/2 - res[0]/2, hy(res_y0 + i*res_p) - res[1]/2, top + res_z]) cube(res);
    for (i = [0:3])
        color("gold") translate([(hx(cap_x) + hx(cap_x + 4))/2 - cap[0]/2, hy(res_y0 + i*cap_p) - cap[1]/2, top]) cube(cap);
    // R5, R6 nastojato: R5 díry (5,11)-(7,11), R6 (9,12)-(7,12), tělo nad prvním vývodem
    for (p = [[5, 11], [9, 12]])
        color("tan") translate([hx(p[0]), hy(p[1]), top + 1]) cylinder(d = 2.5, h = 6.3);
    for (y = term_y())
        color("seagreen") translate([bx + 0.5, y - 5.1, top]) cube([7.6, 10.2, 10]);
}

if (part == "telo") telo();
else if (part == "viko") viko();
else {
    telo();
    soucastky();
    %translate([0, 0, outer_h + 25 + lid_t]) mirror([0, 0, 1]) viko();
}

// kontrola odstupů
_r0 = hy(res_y0) - res[1]/2;
_r1 = hy(res_y0 + 3*res_p) + res[1]/2;
_rx = (hx(res_x) + hx(res_x + 12))/2 + res[0]/2;
echo(str("krabicka zvenku: ", outer_x, " x ", outer_y, " x ", outer_h + lid_t, " mm (s vikem)"));
echo(str("odpor-stena Y: ", _r0 - wall, " / ", outer_y - wall - _r1, " mm"));
echo(str("odpor-stena X: ", outer_x - wall - _rx, " mm"));
echo(str("odpor-viko: ", outer_h - (top + res_z + res[2]), " mm"));
echo(str("vystupek - kondenzator (Y): ", hy(res_y0) - cap[1]/2 - (wall + boss_d), " mm"));
echo(str("kondenzator - svorkovnice: ", (hx(cap_x) + hx(cap_x + 4))/2 - cap[0]/2 - (bx + 0.5 + 7.6), " mm; stena - svorkovnice: ", bx + 0.5 - wall, " mm"));
