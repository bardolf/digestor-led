// Krabička pro RC člen (4× 100 Ω 5 W, 4× 100 nF X2, 2× 470 kΩ, 2× svorkovnice ARK)
// Odstupy odporů v náhledu: echo níže vypíše vzdálenost odporů od stěn a víka.
// Materiál: PETG. Odpory musí být ≥ 10 mm od stěn a víka.
// Render: openscad -D 'part="telo"' -o telo.stl krabicka.scad   (part = "telo" | "viko" | "nahled")

part = "nahled";

// --- deska (univerzální plošný spoj, nařezat na tento rozměr) ---
board_x = 80;      // délka
board_y = 64;      // šířka
board_t = 1.6;
hole_in = 3.5;     // střed montážní díry od okraje desky
board_hole = 3.2;  // díra do desky pro šroub M3 / samořezný 3 mm

// --- krabička ---
clr      = 2;      // vůle kolem desky
wall     = 2.4;
floor_t  = 2.4;
standoff = 6;      // výška sloupků pod deskou
above    = 30;     // volné místo nad deskou (odpory 10 mm nad deskou + 9,5 mm tělo + ~10 mm vzduch)
lid_t    = 2.4;
lip_h    = 3;      // výška osazení víka, které zapadne dovnitř
lip_clr  = 0.3;

inner_x = board_x + 2*clr;
inner_y = board_y + 2*clr;
inner_h = standoff + board_t + above;
outer_x = inner_x + 2*wall;
outer_y = inner_y + 2*wall;
outer_h = floor_t + inner_h;

pilot    = 2.5;    // předvrt pro samořezný šroub 3 mm
clear3   = 3.4;    // průchozí díra pro šroub 3 mm
mount_d  = 4.2;
post_off = 4;      // osa šroubu víka od vnější stěny    // díry pro přišroubování krabičky
cable_d  = 7;      // průchodky kabelů
board_z  = floor_t + standoff;   // spodní hrana desky

// --- součástky (jen pro náhled a kontrolu odstupů) ---
res   = [22, 10, 10];   // odpor 5 W (d × š × v), naměřeno
res_z = 10;             // výška odporu nad deskou
res_p = 13;             // rozteč odporů vedle sebe
cap   = [13, 6, 12];    // odrušovač 100 nF X2, naměřeno
cap_p = 11;             // rozteč kondenzátorů

$fn = 40;

// poloha desky v krabičce (levý dolní roh desky)
bx = wall + clr;
by = wall + clr;

// ---------- tělo ----------
module ear(w, l, t, hole) {
    difference() {
        hull() {
            translate([-w/2, 0, 0]) cube([w, 0.01, t]);
            translate([0, l - w/2, 0]) cylinder(d = w, h = t);
        }
        translate([0, l - w/2, -1]) cylinder(d = hole, h = t + 2);
    }
}

module telo() {
    difference() {
        union() {
            // skořepina
            difference() {
                cube([outer_x, outer_y, outer_h]);
                translate([wall, wall, floor_t]) cube([inner_x, inner_y, outer_h]);
            }
            // sloupky pod desku
            for (p = board_holes())
                translate([p[0], p[1], floor_t - 0.01]) cylinder(d = 7, h = standoff + 0.01);
            // sloupky na šrouby víka (vně kratších stěn, po celé výšce, tisknou se bez podpor)
            for (s = [0, 1])
                hull() {
                    translate([s ? outer_x - 1 : 0, outer_y/2 - 6, 0]) cube([1, 12, outer_h]);
                    translate([s ? outer_x + post_off : -post_off, outer_y/2, 0]) cylinder(d = 10, h = outer_h);
                }
            // uši na přišroubování (na delších stěnách, dole)
            for (x = [outer_x*0.25, outer_x*0.75], s = [0, 1])
                translate([x, s ? outer_y : 0, 0])
                    rotate([0, 0, s ? 0 : 180]) ear(14, 15, 3, mount_d);
        }
        // předvrty ve sloupcích
        for (p = board_holes())
            translate([p[0], p[1], floor_t]) cylinder(d = pilot, h = standoff + 1);
        // předvrty v uších pro víko
        for (s = [0, 1])
            translate([s ? outer_x + post_off : -post_off, outer_y/2, outer_h - 14]) cylinder(d = pilot, h = 15);
        // průchodky kabelů v levé stěně (u svorkovnic): vstup z desky digestoře, výstup do TLPS
        for (y = cable_y())
            translate([-1, y, board_z + board_t + 7]) rotate([0, 90, 0]) cylinder(d = cable_d, h = wall + 2);
        // větrání: pravá stěna (u odporů), pod deskou i nad ní; vzduch jde ven víkem
        for (i = [0:4]) {
            translate([outer_x - wall - 1, wall + 10 + i*9.5, floor_t + 1]) cube([wall + 2, 4, standoff - 2]);
            translate([outer_x - wall - 1, wall + 10 + i*9.5, board_z + board_t + 2]) cube([wall + 2, 4, 12]);
        }
        // větrání: delší stěny u odporů, nad deskou
        for (i = [0:3], s = [0, 1])
            translate([bx + 46 + i*6, s ? outer_y - wall - 1 : -1, board_z + board_t + 3]) cube([3, wall + 2, 10]);
    }
}

function board_holes() = [
    [bx + hole_in,           by + hole_in],
    [bx + board_x - hole_in, by + hole_in],
    [bx + hole_in,           by + board_y - hole_in],
    [bx + board_x - hole_in, by + board_y - hole_in]];

function cable_y() = [by + 15, by + board_y - 15];

// ---------- víko ----------
module viko() {
    difference() {
        union() {
            cube([outer_x, outer_y, lid_t]);
            // osazení dovnitř
            translate([wall + lip_clr, wall + lip_clr, lid_t - 0.01])
                difference() {
                    cube([inner_x - 2*lip_clr, inner_y - 2*lip_clr, lip_h]);
                    translate([1.6, 1.6, -1]) cube([inner_x - 2*lip_clr - 3.2, inner_y - 2*lip_clr - 3.2, lip_h + 2]);
                }
            // uši
            for (s = [0, 1])
                translate([s ? outer_x : 0, outer_y/2, 0])
                    rotate([0, 0, s ? -90 : 90]) ear(10, post_off + 5, lid_t, 0);
        }
        for (s = [0, 1])
            translate([s ? outer_x + post_off : -post_off, outer_y/2, -1]) cylinder(d = clear3, h = lid_t + 2);
        // větrání nad odpory
        for (i = [0:6])
            translate([bx + 42 + i*5.5, by + 8, -1]) cube([2.5, board_y - 16, lid_t + 2]);
    }
}

// ---------- náhled se součástkami ----------
module soucastky() {
    // deska
    color("darkgoldenrod") translate([bx, by, board_z]) difference() {
        cube([board_x, board_y, board_t]);
        for (p = board_holes()) translate([p[0] - bx, p[1] - by, -1]) cylinder(d = board_hole, h = 4);
    }
    top = board_z + board_t;
    // 4× odpor 5 W, nad deskou, vpravo
    for (i = [0:3])
        color("white") translate([bx + 44, by + (board_y - (res[1] + 3*res_p))/2 + i*res_p, top + res_z]) cube(res);
    // 4× kondenzátor X2, uprostřed
    for (i = [0:3])
        color("gold") translate([bx + 17, by + (board_y - (cap[1] + 3*cap_p))/2 + i*cap_p, top]) cube(cap);
    // 2× 470 kΩ
    for (i = [0:1])
        color("tan") translate([bx + 36, by + board_y/2 - 6 + i*12, top + 1.5]) rotate([0, 90, 0]) cylinder(d = 2.5, h = 6.3);
    // 2× svorkovnice ARK 2pól (10,2 × 7,6 × 10)
    for (y = cable_y())
        color("seagreen") translate([bx + 2, y - 5.1, top]) cube([7.6, 10.2, 10]);
}

if (part == "telo") telo();
else if (part == "viko") viko();  // tiskne se vnější plochou dolů, osazení nahoru
else {
    telo();
    soucastky();
    %translate([0, 0, outer_h + 25 + lid_t]) mirror([0, 0, 1]) viko();
}

// kontrola odstupů odporů
_ry0 = by + (board_y - (res[1] + 3*res_p))/2;
echo(str("odpor-stena Y: ", _ry0 - wall, " / ", outer_y - wall - (_ry0 + 3*res_p + res[1]), " mm"));
echo(str("odpor-stena X: ", outer_x - wall - (bx + 44 + res[0]), " mm"));
echo(str("odpor-viko: ", outer_h - lip_h*0 - (board_z + board_t + res_z + res[2]), " mm (osazení víka je jen po obvodu)"));
