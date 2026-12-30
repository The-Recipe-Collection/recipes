# lasagne

kb. 8 adag

## PERT diagram

Csomópontok: kezdés | időtartam | befejezés, órában.

A ragu és a besamel párhuzamosan készül: a besamel a ragu utolsó 0.5 órájában indul (szaggatott nyíl). A ragu ideje kóstolástól függ.

```mermaid
flowchart LR
	sofrito["sofrito<br/>0 | 3 | 3"]
	ragu["ragu<br/>3 | 3.5-4 | 6.5-7"]
	besamel["besamel<br/>6-6.5 | 0.5 | 6.5-7"]
	osszeallitas["összeállítás<br/>6.5-7 | 0.5 | 7-7.5"]
	sutes["sütés<br/>7-7.5 | 1-1.25 | 8-8.75"]
	lasagne(["lasagne"])

	sofrito --> ragu
	sofrito -. "ragu vége - 0.5h" .-> besamel
	ragu --> osszeallitas
	besamel --> osszeallitas
	osszeallitas --> sutes
	sutes --> lasagne
```

## hozzávalók

### ragu

- marhahús, 1.3 kg, nyak || comb || lapocka
- fokhagyma, 3 gerezd
- vörösbor, 0.1 L
- passata, 0.5 L
- só
- bors
- fehérbors
- bazsalikom
- forró víz
- olívaolaj
- sofrito

### sofrito

- zellerszár, 0.5 kg
- hagyma, 0.5 kg
- fokhagyma, 4 gerezd
- aszalt paradicsom, 0.1 kg
- paradicsom, 0.2 kg
- sárgarépa, 1 kg
- vörösbor, 0.3 L
- só
- bors
- fehérbors
- bazsalikom
- forró víz
- olívaolaj

### besamel

- liszt, 8 púpos evőkanál
- 2.8-as tej, 2 L
- vaj, 0.1 kg
- só
- bors
- fehérbors
- szerecsendió

### összeállítás

- ragu
- besamel
- lasagne tészta
- mozzarella, 0.8 kg
- parmezán, 0.25 kg

## eszközök

- konyhai aprító
- fazék, 5 L
- fazék, 5 L
- botmixer
- sajtreszelő
- jénai tál || tepsi, 2 db, nagy
- húsdaráló
- lapos habverő

## elkészítés

### sofrito, 3h

1. az összes zöldség előkészítése, megtisztítása
2. az összes hozzávaló konyhai aprítóban pépesítése
3. összes előkészített és eddig fel nem használt releváns hozzávaló fazékba rakása
4. fűszerezés kóstolás alapján
5. főzés kb 2 órán keresztül, kevergetve
6. botmixerrel simára pépesíteni
7. done

### ragu, 3.5h-4h

1. marhahús ledarál, apró lyukú, 1-1.5mm
2. olívaolaj hevít
3. hús pirít
4. borral párol
5. sofrito hozzáad
6. fűszerez
7. főzés kb 2 órán keresztül, kevergetve
   - 7.1 szükség esetén forró víz pótol
8. passata hozzáadás
9. utánfűszerezés
10. főzés kb 2 órán keresztül, kevergetve
11. done

### besamel, 0.5h

1. vaj olvaszt
2. liszt aranybarnára pirít
3. tejjel apránként kevergetés közben beleönt
4. fűszerez
5. folyamatos kevergetés közben besűrít
6. done

### összeállít, 0.5h

1. parmezán lereszel
2. mozzarella vékonyan felvág
3. tepsi aljára ragu vékonyan
4. stackel, 3 réteg
   - 4.1 tészta
   - 4.2 ragu
   - 4.3 besamel
   - 4.4 `if réteg == 3 goto 5`
   - 4.5 reszelt parmezán
   - 4.6 mozzarella beletépked
   - 4.7 `goto 4.1`
5. done

### sütés, 1h-1.25h

1. sütés 190C, 1h-1.25h
