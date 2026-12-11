# Derivation record: eight master orders for box 47

Date: 2026-12-10. Subject: eight Laurent coefficients of five-loop master propagator integrals of Georgoudis, Goncalves,
Panzer, Pereira, Smirnov and Smirnov (arXiv:2104.08272; below "the authors"; their ancillary file MasterExpansions.m), one
order beyond each master's published depth, added to the master catalogue p-master-catalogue.json as data version
ggppss-5L-v4-rc8. Normalisation as in the catalogue (the authors' G-scheme: d = 4 - 2 eps, p^2 = 1, every loop divided by
eps G(1,1)). Symbols as in the catalogue: zeta(n), pi, MZV(a,b,..) = sum over m1 > m2 > .. >= 1 of m1^-a m2^-b .. (so
MZV(5,3) = the authors' MZV[3,5] = 0.0377076729848475440113...). intN@k is the eps^k coefficient of the authors' master int[N]
(catalogue symbol ggppss_int_N).

Why these eight: box 47's held entries need, at eps^0, exactly one combination of unknown orders (the same for every entry, up
to a rational factor per entry):
U47 = int6@5 - 4/33 int8@7 + 35/27 int11@7 + 17/6 int17@6 + 256/3 int38@7 + 64/9 int41@6 + 286/3 int47@7 + 143/18 int50@6.
With the eight values below, U47 = 23139213*MZV(5,3)/220-52308*MZV(5,3)*zeta(3)/11-60136*MZV(5,3,3)/33+31499159*MZV(7,3)/1232+75981569887*pi^10/3457792800-150340*pi^2*zeta(9)/11+157562641550557*pi^4/5542732800-16777250651*pi^4*zeta(3)/4276800+111869317*pi^4*zeta(3)^2/178200-2014880789*pi^4*zeta(5)/356400-233168183*pi^4*zeta(7)/71280+900476022799*pi^6/242494560-741198329*pi^6*zeta(3)/1122660-3788597*pi^6*zeta(5)/8019+131203900799*pi^8/359251200-194690603*pi^8*zeta(3)/3742200+34505221283*zeta(11)/19008+6263063053665481*zeta(3)/554273280-55425773149*zeta(3)*zeta(5)/35640-6373641463*zeta(3)*zeta(7)/5940-726303590693*zeta(3)^2/855360+60811804*zeta(3)^2*zeta(5)/297+187001669*zeta(3)^3/5940+12223538675503*zeta(5)/1399680-32131841947*zeta(5)^2/55440+6056103619807*zeta(7)/855360+23256424721*zeta(9)/4752-6192817528052818327/119723028480
= -11315776.367650203077213120020060652422493664734481 (50 significant digits).

## 1. The eight values
Exact forms exactly as written into the catalogue; 50 significant digits computed from them (PARI/GP at 120 digits).

| order | 50 significant digits | kind |
|---|---|---|
| int6@5 | -202814.83882551254613578598390553052206442893823957 | factorised |
| int8@7 | 920593.18894898316412453292419451371074249556531408 | factorised |
| int11@7 | -2147808.4193985444811866000907922388208995618340575 | factorised |
| int17@6 | 1671.3126569966715131944345295048304057809679889910 | factorised |
| int38@7 | 522146.01857312148784204181344749112632038010214092 | two-loop kite |
| int41@6 | -5339603.9800471523016839758355310815315738437894931 | two-loop kite |
| int47@7 | -369406.34789056369589469827023650893195282680739198 | two-loop kite |
| int50@6 | 2568950.1410996492439954816541370239071632534137162 | two-loop kite |

- int6@5 = -11417741/3+3331214/3*zeta(3)+290011/90*pi^4+683278*zeta(5)+177662/567*pi^6-401962/3*zeta(3)^2-6637/9*pi^4*zeta(3)+507290*zeta(7)+1117777/37800*pi^8-144124*zeta(3)*zeta(5)+15552*MZV(5,3)-11677/15*pi^4*zeta(5)-38936/567*pi^6*zeta(3)+95836/9*zeta(3)^3+4587110/9*zeta(9)+23959/90*pi^4*zeta(3)^2+540427/72765*pi^10-270988*zeta(3)*zeta(7)-1069773/7*zeta(5)^2+143370/7*MZV(7,3)
- int8@7 = 996067180253/98304-9632050201/3072*zeta(3)-891634949/92160*pi^4-501583115/256*zeta(5)-4120601/4536*pi^6+84246821/192*zeta(3)^2+7375873/2880*pi^4*zeta(3)-83669263/64*zeta(7)-688211/9450*pi^8+3907903/8*zeta(3)*zeta(5)-15552*MZV(5,3)+85471/48*pi^4*zeta(5)+124480/567*pi^6*zeta(3)-638185/18*zeta(3)^3-141666355/144*zeta(9)-11845/36*pi^4*zeta(3)^2-1220899/194040*pi^10+655559/2*zeta(3)*zeta(7)+2392479/14*zeta(5)^2-242325/28*MZV(7,3)+56160*pi^2*zeta(9)+188521/96*pi^4*zeta(7)+11047/54*pi^6*zeta(5)+203117/9450*pi^8*zeta(3)+3888*zeta(3)*MZV(5,3)-78334*zeta(3)^2*zeta(5)-197057989/128*zeta(11)+7488*MZV(5,3,3)
- int11@7 = -21237881427/1024+1718464469/256*zeta(3)+166215569/7680*pi^4+70403885/16*zeta(5)+941169/448*pi^6-16180619/16*zeta(3)^2-100177/16*pi^4*zeta(3)+179258795/64*zeta(7)+6296821/40320*pi^8-1209125*zeta(3)*zeta(5)+57105/4*MZV(5,3)-471157/120*pi^4*zeta(5)-29869/54*pi^6*zeta(3)+88931*zeta(3)^3+29222735/16*zeta(9)+4765/6*pi^4*zeta(3)^2+24954683/2328480*pi^10-2836391/4*zeta(3)*zeta(7)-41526861/112*zeta(5)^2+449361/112*MZV(7,3)-5292*pi^2*zeta(9)-2807809/1200*pi^4*zeta(7)-326341/945*pi^6*zeta(5)-2401831/63000*pi^8*zeta(3)-16524/5*zeta(3)*MZV(5,3)+150628*zeta(3)^2*zeta(5)+402054253/320*zeta(11)-3528/5*MZV(5,3,3)
- int17@6 = 2020614359/12288-10819103/192*zeta(3)-1128757/5760*pi^4-268259/8*zeta(5)-23999/1296*pi^6+400129/48*zeta(3)^2+4579/80*pi^4*zeta(3)-396585/16*zeta(7)-354377/216000*pi^8+19579/2*zeta(3)*zeta(5)-3969/5*MZV(5,3)+3563/60*pi^4*zeta(5)+484/81*pi^6*zeta(3)-8729/9*zeta(3)^3-210616/9*zeta(9)-1247/90*pi^4*zeta(3)^2-47903/291060*pi^10+8993*zeta(3)*zeta(7)+64689/14*zeta(5)^2-5751/14*MZV(7,3)
- int38@7 = 122684624387/40960-128597265/128*zeta(3)-1264529/480*pi^4-198754491/320*zeta(5)-14867803/60480*pi^6+153859*zeta(3)^2+18445/24*pi^4*zeta(3)-12178635/32*zeta(7)-1935307/108000*pi^8+170660*zeta(3)*zeta(5)-18711/10*MZV(5,3)+76721/180*pi^4*zeta(5)+104584/1701*pi^6*zeta(3)-351764/27*zeta(3)^3-5987995/27*zeta(9)-10346/135*pi^4*zeta(3)^2-3961019/4365900*pi^10+217084/3*zeta(3)*zeta(7)+2552573/70*zeta(5)^2-4779/14*MZV(7,3)
- int41@6 = -850933711/30+26680360/3*zeta(3)+21056783/900*pi^4+28789698/5*zeta(5)+925754/405*pi^6-19042159/15*zeta(3)^2-1422563/225*pi^4*zeta(3)+17835739/5*zeta(7)+64624277/378000*pi^8-7353858/5*zeta(3)*zeta(5)+17496*MZV(5,3)-95778/25*pi^4*zeta(5)-57814/105*pi^6*zeta(3)+514176/5*zeta(3)^3+2193396*zeta(9)+329591/450*pi^4*zeta(3)^2+4007093/363825*pi^10-3968668/5*zeta(3)*zeta(7)-14656437/35*zeta(5)^2+28674/7*MZV(7,3)
- int47@7 = -5789667848858029/2902376448+1012951527581/1679616*zeta(3)+9695224817/6718464*pi^4+88993167233/233280*zeta(5)+533212831/3674160*pi^6-217644163/2592*zeta(3)^2-2506319/6480*pi^4*zeta(3)+349460575/1296*zeta(7)+21736069/1701000*pi^8-10879013/108*zeta(3)*zeta(5)+14913/5*MZV(5,3)-150481/540*pi^4*zeta(5)-8888/243*pi^6*zeta(3)+198650/27*zeta(3)^3+20578015/108*zeta(9)+805/18*pi^4*zeta(3)^2+880069/1091475*pi^10-158021/3*zeta(3)*zeta(7)-1793147/70*zeta(5)^2+5625/7*MZV(7,3)
- int50@6 = 299058139947/20480-5435807449/1280*zeta(3)-133101079/12800*pi^4-890552947/320*zeta(5)-10776407/10080*pi^6+91200803/160*zeta(3)^2+6443639/2400*pi^4*zeta(3)-158524813/80*zeta(7)-19686809/201600*pi^8+2863253/4*zeta(3)*zeta(5)-22356*MZV(5,3)+1336841/600*pi^4*zeta(5)+545011/1890*pi^6*zeta(3)-1574413/30*zeta(3)^3-19444805/12*zeta(9)-135971/300*pi^4*zeta(3)^2-14180483/1455300*pi^10+2909257/5*zeta(3)*zeta(7)+20879931/70*zeta(5)^2-67500/7*MZV(7,3)

## 2. The four factorised orders: int6@5, int8@7, int11@7, int17@6
Each of these masters is, by its graph in the authors' list, the product of two lower-loop propagator integrals: a three- or
four-loop block times a closed Gamma-function part. Two derivations, the first on 2026-12-07, the second on 2026-12-10, and a
third, numerical evaluation (at the end of this section):
- First derivation (2026-12-07): the integer block reduced by the published Forcer program (for int8 the block's five-line vertex
  split by an auxiliary line, numerator q.q), its masters expanded with Forcer's published master table, times the exact
  closed form of the other factor. It reproduced every published order of the four masters first (10, 11, 11 and 10 orders
  of the catalogue; 0 differences).
- Second derivation (2026-12-10): the graphs read again from the authors' list; each factor reduced exactly by the published
  Forcer program (FORM 5.0.0; for int8 the five-line vertex split by a propagator-free line), its master integrals expanded
  with Forcer's published table (exactly through eps^9; the one-loop G-functions through eps^12), the product expanded in
  exact rational arithmetic by its own code, and Forcer's constants mapped to the catalogue's symbols.
  It first reproduced every published order exactly, in the authors' file (int6 10 of 10, int8 12 of 12, int11 12 of 12,
  int17 11 of 11 orders) and in the catalogue. Its four new orders were written down before the first derivation's values
  were opened, and are equal to them as exact expressions (difference 0). It was not blind: its author had read a note that
  quotes the first derivation's four values before starting.
- Shared by the two: the Forcer program and its published master table, and the reading of each graph as a product of two
  factors. Not shared: the reduction runs and inputs, the expansion and composition code, the symbol map.
- The constant MZV(5,3,3): int8@7 and int11@7 contain MZV(5,3,3) (weight 11), which no published order of these masters
  contains, so the reproduction does not test its map. Both derivations map Forcer's constant z5z3z3 to MZV(5,3,3) in the
  sum convention above, the same map vakint itself uses for Forcer's constants and the convention of the authors'
  MZV[3,3,5]. The third evaluation below measures this map: int8@7 carries +7488*MZV(5,3,3) and int11@7 carries
  -3528/5*MZV(5,3,3); with that one constant read in another argument order (MZV(3,3,5) in int8@7, MZV(3,5,3) in int11@7),
  the two orders agree with the third evaluation to 4.0 and 6.2 digits instead of 36.1 and 35.0. The maps of z5z3 and z7z3
  are tested by the reproduction.

### Third evaluation: two-fold Mellin-Barnes integral without a reduction program
A third, blind evaluation (it saw neither the values nor the notes of the two derivations), by the same code and the same
two-fold Mellin-Barnes representation of the kite as the third check of the kites (section 4). Each master is read from its
graph as a one-loop bubble or a two-loop sunset (closed Gamma functions) times a two-loop kite whose lines carry one-loop
insertions as eps-dependent indices. With K(a1,..,a5) the kite with external vertices X, Y, internal vertices U, W and lines
a1 = X-U, a2 = X-W, a3 = Y-U, a4 = Y-W, a5 = U-W:
  int6 = G(1,1) * G(1,1)^2 K(1,1,1,1,2 eps) / (eps G(1,1))^5,
  int8 = G(1,1) * G(1,1)^2 K(1,1,eps,1,eps) / (eps G(1,1))^5,
  int11 = G(1,1) * G(1,1)^2 K(eps,1,1,eps,1) / (eps G(1,1))^5,
  int17 = G(1,1) G(1,eps) * G(1,1) K(1,1,1,1,eps) / (eps G(1,1))^5.
The representation is continued analytically from a real eps where straight contours separate all poles down to eps = 0,
adding the residue of every pole that crosses a contour; values on circles |eps| = 0.06 and 0.08 at 128 points; Laurent
coefficients by the discrete Cauchy integral; 45 working digits. Not used: any reduction program or master table (neither
Forcer nor its table), the one-fold series of the kite, the exact forms of either derivation, any MZV basis or conversion
(the evaluation gives numbers only).
- Reproduction first: every published order of the four masters (45 coefficients: int6 eps^-5 to eps^4, int8 and int11
  eps^-5 to eps^6, int17 eps^-5 to eps^5), each to at least 38.7 digits in the setting the values are taken from (at least
  29.6 in the coarsest); the three published zeros below 4e-48. Planted defect: one line index of int8 changed by 1/1000
  makes the reproduction fail (the published zero at eps^-5 becomes 5.7e-5; the nonzero orders agree to 1.9 to 3.4 digits
  only).
- Result, 35 significant digits, compared with the values of section 1 rounded to the check's last printed place:
  int6@5 = -202814.83882551254613578598390553052: equal at all 35 digits.
  int8@7 = 920593.18894898316412453292419451371: equal at all 35 digits.
  int11@7 = -2147808.4193985444811866000907922388: equal at all 35 digits.
  int17@6 = 1671.3126569966715131944345295048304: equal at all 35 digits.
  Against the 50-digit values of section 1 the agreement (-log10 of the relative difference) is 35.0, 36.1, 35.0 and 35.5
  digits.
- Why 35 digits: three settings per master, differing in the radius, the final contour, the residue structure and the step
  (for int8 and int11 also in the labelling of the kite; the kite of int6 and int17 is symmetric under every relabelling);
  the two most different settings agree with each other to at least 39.2 digits on the new orders, and each agrees with
  every published order to at least 38.7 digits. The 35 digits rest on this agreement between settings, not on a rigorous
  error bound.
- What it shares with the two derivations: (i) the reading of each master's graph from the authors' graph lists, read once
  more on its own; (ii) the normalisation as read from the paper (d = 4 - 2 eps, p^2 = 1, every loop divided by eps G(1,1));
  (iii) the standard one-loop function G(a,b) for the simple factors and the insertions. Points (i) and (ii) are fixed by the
  reproduction of the 45 published coefficients; a misread index fails there, as the planted defect shows. Nothing else is
  shared: not Forcer or its master table, not the expansion and composition code, not the exact forms or the symbol map.
  With the third check of the kites (section 4) it shares its code and representation.
- So the four factorised orders stand on three evaluations: two exact derivations that agree as exact expressions and one
  numerical evaluation that uses no reduction program, no master table and no MZV conversion.

## 3. The four two-loop kites: int38@7, int41@6, int47@7, int50@6
After the one-loop insertions are integrated out (bubbles and sunsets give eps-dependent indices and Gamma-function factors),
each of these masters is a two-loop kite with eps-dependent indices. Two exact derivations, made without contact with each
other:
- First derivation (PARI/GP): Kotikov's one-fold series for a class of two-loop kites (A. V. Kotikov, Phys. Lett. B375 (1996)
  240, eqs. (13) and (18)), reached from each kite through the kite's Z2 x S6 symmetry; the series summed numerically (direct
  terms plus a Bernoulli-polynomial tail), values at 320 digits on 320 points of the circle |eps| = 1/40, Laurent coefficients
  by the discrete Cauchy integral; the exact form by an integer-relation search on pi-free constants, with the pi-part
  predicted from the published lower orders by a fitted ansatz. It reproduced every published order of the four masters
  exactly first (and of six further kites and a validation master). Controls: a two-fold Mellin-Barnes integral of each kite
  core at two real eps (agreement 54 to 63 digits), and a 560-digit rerun with a blind integer-relation search WITHOUT the
  ansatz, which returns the identical exact forms for all four: for int47@7 and int50@6 from another member of the class; for
  int38@7 and int41@6 from the same member as the 320-digit values (their other member fails at this precision, a
  Gamma-function pole in the series arithmetic), so that for these two the rerun tests the precision, the point set, the sum
  truncation and the Laurent extraction but not the symmetry map, which the Mellin-Barnes control tests.
- Second derivation (Mathematica): the same one-fold series (Kotikov's eqs. (13) and (18) combined; checked against a
  Mellin-Barnes evaluation at a generic point), reached through the same symmetry, with two other members of the class per
  kite; the eps-expansion done exactly by its own nested-sum code (Z-sums, algorithm A of Moch, Uwer and Weinzierl), reduced
  to MZVs with the tables of the MZV Data Mine. The two members give the identical exact expression. It reproduced every
  published order of the four masters exactly first (46 orders, 92 of 92 comparisons). Control: a third member evaluated in
  closed form (3F2 at unit argument) at complex eps, Laurent coefficients by a Cauchy integral: agreement to about 83 digits,
  without the nested-sum code or the MZV tables.
- The two exact forms are the same rational polynomial for all four new orders (and for the 40 published orders both carry).
- WHAT THEY SHARE: both start from the same published one-fold series for a class of two-loop kites, reached through the
  kite's Z2 x S6 symmetry, and both read the kite of each master from the authors' graph lists, each on its own; both take
  the normalisation from the paper. WHAT NOT: the code (PARI/GP against Mathematica), the members of the class used, and the
  way to the exact form (high-precision numerics, Cauchy integral and integer-relation search against an exact nested-sum
  expansion with tabulated MZV reductions). Each reproduced every published order of its masters. Each has its own
  Mellin-Barnes check, which does not use the one-fold series (the first: each kite core at two real eps, 54 to 63 digits;
  the second: its combined series at one generic point, 12 digits). Each fixed its normalisation by reproducing every
  published order of each kite exactly.
  NOT DONE by either: a second representation of the kite for the exact form (both exact forms rest on the one-fold series).

## 4. Third check: direct numerical evaluation without the one-fold series
A third, blind evaluation (it saw neither the values nor the notes of the two derivations) by a two-fold Mellin-Barnes
representation of the kite with general indices, derived by the check itself from Feynman parameters (the published general
representation was not used); continued analytically from a real eps where straight contours separate all poles down to
eps = 0, adding the residue of every pole that crosses a contour; values on circles |eps| = 0.06 and 0.08 at 128 points;
Laurent coefficients by the discrete Cauchy integral; 45 working digits. Not used: the one-fold series, any hypergeometric-sum
formula for the kite, the Gegenbauer technique, any reduction.
- Reproduction first: every published order of the four masters, eps^-5 up to the last published one (46 coefficients): each
  nonzero one to at least 38 digits, each published zero below 1e-35. Unit test: the plain kite in d = 4 gives 6 zeta(3) to
  7e-19. Planted defect: one line index of int38 changed by 1/1000 makes the reproduction fail (published zeros become 3.7e-9
  and -8.0e-6; other orders agree to 2.1 to 4.4 digits only).
- Result, 35 significant digits, compared with the values of section 1 rounded to the check's last printed place:
  int38@7 = 522146.01857312148784204181344749113: equal at all 35 digits.
  int41@6 = -5339603.9800471523016839758355310815: equal at all 35 digits.
  int47@7 = -369406.34789056369589469827023650893: equal at all 35 digits.
  int50@6 = 2568950.1410996492439954816541370239: equal at all 35 digits.
  The 40 published nonzero orders that both tables carry are equal in the same way (44 of 44 common rows, none differing).
- Why 35 digits: three settings per master, differing in the labelling of the kite (its graph symmetries), the final contour,
  the residue structure, the radius and the step; the two most different settings agree to at least 38.4 digits on every
  order, new and published. The 35 digits rest on this agreement between settings, not on a rigorous error bound.
- What it shares with the two derivations: (i) the reading of each master's graph from the authors' graph lists (which lines
  form bubbles or sunsets and where they sit on the kite), read a third time on its own; (ii) the normalisation as read from
  the paper (d = 4 - 2 eps, p^2 = 1, every loop divided by eps G(1,1)); (iii) the standard one-loop function for the
  insertions. Points (i) and (ii) are fixed by the reproduction of the 46 published coefficients; a misread index or
  normalisation fails there, as the planted defect shows. Nothing else is shared.
- So the four kite orders stand on three evaluations: two exact derivations that agree symbolically and one numerical
  evaluation that uses neither their series nor their values.

## 5. Dependent orders changed by the substitution
The catalogue also holds dependent orders: published relations that give an order of one master in terms of known numbers
and of unknown orders UNKNOWN(master, k) of others. Its loader requires every UNKNOWN reference to name an order that is
still free (above the master's known depth); a catalogue that adds the eight values but keeps references to them is refused
at load. So, in every dependent text that names one of the eight, each such reference is replaced by the added value in
parentheses, every other byte unchanged. Six texts are concerned:
- int40@6: names int47@7; UNKNOWN references 45 -> 44; still dependent: yes.
- int43@4: names int47@7; UNKNOWN references 56 -> 55; still dependent: yes.
- int52@3: names int47@7; UNKNOWN references 29 -> 28; still dependent: yes.
- int72@4: names int47@7; UNKNOWN references 14 -> 13; still dependent: yes.
- int80@3: names int47@7; UNKNOWN references 45 -> 44; still dependent: yes.
- int249@3: names int38@7, int41@6, int47@7, int50@6; UNKNOWN references 124 -> 120; still dependent: yes.
Check: each new text equals the old text with UNKNOWN(pair) := value, both byte for byte and as an exact rational polynomial;
the other unknown references of each text are unchanged; no other text names any of the eight; all six stay dependent. The
four factorised orders are named by no dependent text.
Where they are read: the package value of every one of the 70 entries of box 47 reads all six changed texts (at eps^0;
int40@6, int52@3 and int80@3 also at eps^-1), as a test catalogue that tags each of the six texts with its own symbol shows.
With the updated catalogue, each of these values equals the value before the update with the eight unknown orders replaced
by their values: at eps^0 the part known before plus lambda_e x U47 (lambda_e: the entry's rational factor, listed in the
release asset vk5l-s12349d-<keying>-sw2n-unblocked-entries.tsv, the same table in both keyings, which is unblocked-entries.tsv
in the repository's dataset folder), with no unknown order left; every pole coefficient is unchanged
exactly, also where a changed text is read (there the contributions of int47@7 through the dependent texts and directly
cancel, as they did before).

## 6. What this update does not change
Every other master order, every terminal row and every other file of the master data are byte-identical. The file
masters/original/ggppss_catalogue.ggppss-5L-v3.10.json.gz is a reference copy of the published source (catalogue schema
version 1), not read for values; it does not carry the eight orders and is unchanged.
