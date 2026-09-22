"""25–36. óra"""


def all_lessons():
    return [
        {
            "n": 25,
            "title": "További tanácsok: reklám és érzelem",
            "topic": "V. Védekezés a digitális világ veszélyei ellen",
            "tk": "54–55. oldal",
            "goals": [
                "Megkülönbözteted a hírt és a reklámot.",
                "Felismered: a kép érzelmet akar kelteni.",
                "Egy mondatban megfogalmazod: mit akar tőlem?",
            ],
            "tools": "PPT képernyőképekkel (reklám vs. infó), Word. Nincs közösségi oldalra belépés.",
            "timing": [
                ("0–12", "Reklám vs. információ. Rejtett reklám a tankönyv szerint."),
                ("12–22", "Két kép a PPT-n: melyik mit akar."),
                ("22–38", "Gyakorló + extra."),
                ("38–45", "Wordwall, ha megy."),
            ],
            "notes": "Ne küldd a gyerekeket TikTokra/Instára. A példák a PPT-n legyenek.",
            "links": [
                ("Wordwall – tényellenőrzés / reklám", "https://wordwall.net/play/53872/447/864"),
                ("LearningApps", "https://learningapps.org/18578178"),
            ],
            "ppt_lead": "A reklám eladni akar. A hír tájékoztatni. Nem mindig könnyű szétválasztani.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Két szándék",
                    "left": ("Információ", "Mikor van a szünet? Mennyi a hőmérséklet? Ki nyert?"),
                    "right": ("Reklám", "Vedd meg. Kattints. Csak ma. Te is ilyen lehetsz."),
                },
                {
                    "kind": "list",
                    "title": "Mit kérdezz a képtől",
                    "items": [
                        "Ki készítette?",
                        "Mit akar, hogy csináljak?",
                        "Hogy érzem magam tőle: siettet, ijeszt, iriggyé tesz?",
                        "Ha bizonytalan vagy: nem kattintasz.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Írj egy példát reklámra és egy példát információra.", "rows": 2},
                    {"text": "A tanári képen mit akartak tőled? Egy mondat.", "rows": 2},
                    {"text": "Mi a rejtett reklám, saját szavaiddal?", "rows": 2},
                ],
            },
            "extra": {
                "title": "Szókereső: reklám és hír",
                "words": ["REKLAM", "HIR", "ERZELEM", "KATTINTS", "TENY"],
                "grid": [
                    "REKLAMXXXX",
                    "XXHIRXXXXX",
                    "ERZELEMXXX",
                    "KATTINTSXX",
                    "XXXXTENYXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                ],
            },
        },
        {
            "n": 26,
            "title": "Levélszemét, jelszó + Dolgozat 2",
            "topic": "V. Védekezés a digitális világ veszélyei ellen",
            "tk": "56–57. oldal",
            "assess": "dolgozat",
            "goals": [
                "Felismered a spamt: nem kért üzenet, gyanús kérés.",
                "Jó jelszó: hosszú, nem születésnap, nem a neved.",
                "Kitöltöd a IV–V. dolgozatot: a sárga mezőbe A, B vagy C.",
            ],
            "tools": "Rövid PPT, háló, Word dolgozat. Titkosírás nincs a dolgozatban.",
            "timing": [
                ("0–10", "Spam és jelszó — 4 dia. Gyakorló jelszót NEM használunk sehol."),
                ("10–40", "Dolgozat: betű a sárga mezőbe."),
                ("40–45", "Mentés."),
            ],
            "notes": "DOLGOZAT 2. Betűs lap, mint az 1. óra és a 10. dolgozat. A tankönyv kódtörős játéka maradhat szorgalmi a dolgozat UTÁN, külön lapon, kulcs nélkül a diáknál. SNI: extra idő; az 1–3. feladat (12 pont) elég, ha lassú.",
            "eval": "Írásbeli jegy. Sáv: 91–100% 5 … 50% alatt 1.",
            "ppt_lead": "A jelszó zár. A spam kopogtat, de nem kell ajtót nyitni.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Jó jelszó — három igen",
                    "items": [
                        ("Hosszú", "Ne négy betű legyen. Több karakter nehezebb kitalálni."),
                        ("Nem a neved", "Se születésnap, se kutya, se 1234."),
                        ("Titok", "Nem írod a füzet fedelére. Nem mondod a padtársnak."),
                    ],
                },
                {
                    "kind": "list",
                    "title": "Spam — ha ilyet látsz",
                    "items": [
                        "Nem kérted, mégis jött.",
                        "Siettet: „azonnal kattints”.",
                        "Adatot, jelszót, fotót kér.",
                        "Nem nyitod meg. Szülőt / tanárt szólsz.",
                    ],
                },
            ],
            "takeaways": [
                "A jelszó nem a neved.",
                "A spamnek nem válaszolunk.",
                "A dolgozat a saját mappában készül.",
            ],
            "ppt_practice": [
                "Másold a dolgozatot a saját mappádba.",
                "A sárga mezőbe egy betűt írj: A, B vagy C.",
                "Mentés: 4dk_o26_vezeteknev_keresztnev.docx",
            ],
            "practice": {
                "intro": "Dolgozat. 20 pont. A sárga mezőbe csak egy betűt írj (A, B vagy C). Nem kell mondat. Jelszót sehol ne használj a való életben ebből a lapról.",
                "selfeval": False,
                "tasks": [
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Milyen üzenet? Írd a sárga mezőbe a betűt.",
                        "item_header": "Szöveg",
                        "choices": [
                            ("A", "megbízható hír"),
                            ("B", "reklám"),
                            ("C", "álhír / gyanús"),
                        ],
                        "items": [
                            ("Az iskola honlapja: holnap tanítási szünet van.", "A"),
                            ("Vegyél most, utolsó darab, csak ma!", "B"),
                            ("Szenzáció: a tanárod milliót nyert, add meg a jelszavad!", "C"),
                            ("Ingyen tablet, csak a születési adataid kellenek.", "C"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Jó vagy rossz jelszó? Írd a betűt. Ezeket sehol ne használd.",
                        "item_header": "Jelszó (csak példa)",
                        "choices": [
                            ("A", "jó jelszó"),
                            ("B", "rossz jelszó"),
                        ],
                        "items": [
                            ("anna2016", "B"),
                            ("KekHaz!alma7", "A"),
                            ("1234", "B"),
                            ("kutya", "B"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Levélszemét (spam) vagy rendes üzenet? Írd a betűt.",
                        "item_header": "Üzenet",
                        "choices": [
                            ("A", "spam / levélszemét"),
                            ("B", "rendes üzenet"),
                        ],
                        "items": [
                            ("Ismeretlen: Nyerd meg az autót, kattints most!", "A"),
                            ("Tanár: Holnap hozzátok a füzetet.", "B"),
                            ("Azonnal add meg a jelszavad, különben töröljük a fiókod.", "A"),
                            ("Osztálytárs: Kölcsönadnád a ceruzádat szünetben?", "B"),
                        ],
                    },
                    {
                        "kind": "mc",
                        "points": 4,
                        "text": "Válaszd ki a helyeset. A sárga mezőbe egy betűt írj.",
                        "questions": [
                            {
                                "q": "Mire való a kulcsszó?",
                                "choices": [
                                    ("A", "keresésre a neten"),
                                    ("B", "rajzolásra"),
                                    ("C", "a gép bekapcsolására"),
                                ],
                                "answer": "A",
                            },
                            {
                                "q": "Micsoda az .xlsx fájl?",
                                "choices": [
                                    ("A", "kép"),
                                    ("B", "táblázat"),
                                    ("C", "bemutató"),
                                ],
                                "answer": "B",
                            },
                            {
                                "q": "Miért írjuk le a kép forrását?",
                                "choices": [
                                    ("A", "hogy szebb legyen"),
                                    ("B", "mert nem a miénk, jelezzük"),
                                    ("C", "hogy nagyobb legyen a fájl"),
                                ],
                                "answer": "B",
                            },
                            {
                                "q": "Mit csinálsz a spammel?",
                                "choices": [
                                    ("A", "megnyitom és rákattintok"),
                                    ("B", "nem nyitom meg, szólok felnőttnek"),
                                    ("C", "beírom a jelszavam"),
                                ],
                                "answer": "B",
                            },
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Igaz vagy hamis? Írd a betűt.",
                        "item_header": "Állítás",
                        "choices": [
                            ("A", "igaz"),
                            ("B", "hamis"),
                        ],
                        "items": [
                            ("A jelszót a füzet fedelére írjuk, hogy ne felejtsük el.", "B"),
                            ("Ha siettet (azonnal kattints), az gyanús.", "A"),
                            ("Keresésnél egyetlen szó mindig elég.", "B"),
                            ("A más képét szabad sajátunkként bemutatni.", "B"),
                        ],
                    },
                ],
            },
            "key": [
                "20 pont. 18–20: 5; 15–17: 4; 13–14: 3; 11–12: 2; 0–10: 1.",
                "Minden sárga mező 1 pont. Kis-nagybetű mindegy.",
                "1: A hír, B reklám, C álhír/gyanús.",
                "2: B, A, B, B — jó a hosszú, nem név/szám.",
                "3: A spam, B rendes.",
                "4: A, B, B, B.",
                "5: B, A, B, B.",
            ],
        },
        {
            "n": 27,
            "title": "Ismételjünk! Robotika",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "58–59. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_014",
            "goals": [
                "Felidézed: előre, hátra, balra, jobbra.",
                "Rövid lépéssort írsz rácsra.",
                "A nyilakat begépeled, nem papírkártyázol.",
            ],
            "tools": "PPT, Word, háló (rácskép), padlórobot ha van — 5 perc demo.",
            "timing": [
                ("0–10", "Humanoid vs. ipari robot — tankönyv. PPT."),
                ("10–18", "Parkos hibakeresés szóbeli / rács a kivetítőn."),
                ("18–40", "Gyakorló: nyilak FEL, LE, BAL, JOBB."),
                ("40–45", "Zárás."),
            ],
            "notes": "Scratch a 32–33. órán. Ma a rács. Padlórobot bónusz.",
            "links": [
                ("NKP – algoritmusok a hétköznapokban", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_014"),
            ],
            "ppt_lead": "A robot azt csinálja, amit leírtál — akkor is, ha hibás.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Négy utasítás",
                    "items": [
                        ("FEL / előre", "Egy mező a nyíl irányába."),
                        ("BAL, JOBB", "Fordulás vagy lépés — ma: a rácson a felirat szerint."),
                        ("Sorrend", "A lista tetejétől lefelé hajtódik végre."),
                    ],
                },
                {
                    "kind": "idea",
                    "title": "A hiba a programban van",
                    "text": "Ha a robot a fűre lép, nem ő a hibás.\nA lépéssort javítjuk.",
                },
            ],
            "practice": {
                "intro": "A rácskép a hálón van (o27_racs.png). Nyisd meg, nézd. A lépéseket IDE írd: FEL, LE, BAL, JOBB.",
                "tasks": [
                    {"text": "Írj egy lépéssort a Start mezőtől a Csillagig. Szavak: FEL LE BAL JOBB, vesszővel.", "rows": 2},
                    {"text": "Ha a robot egy mezővel arrébb ment, mint kellett volna: melyik lépést cserélnéd?", "rows": 2},
                ],
            },
        },
        {
            "n": 28,
            "title": "A robot irányítása",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "60–61. oldal",
            "goals": [
                "Adott célmezőre útvonalat tervezel.",
                "Falnak nem ütközöl a rácson.",
                "Ha van padlórobot, kipróbálod ugyanazt a sort.",
            ],
            "tools": "Háló, 3 rácsfeladat (könnyű/közepes/plusz), Word, padlórobot vagy képernyős rács.",
            "timing": [
                ("0–8", "Mit ért a robot: csak a saját nyelvét."),
                ("8–38", "Három rács, sorrendben. Aki kész, a plusz."),
                ("38–45", "Egy út kivetítése, javítás."),
            ],
            "notes": "A tehetseggondozas.hu irányos játékait a tanár megnyithatja.",
            "links": [
                ("Irányok, algoritmusjátékok (tehetséggondozás)", "https://www.tehetseggondozas.hu/?f0=Algoritmus_jatekok__Iranyok"),
            ],
            "ppt_lead": "A robot nem kitalálja az utat. Te írod le.",
            "slides": [
                {
                    "kind": "steps",
                    "title": "Tervezés rácson",
                    "steps": [
                        "Hol a Start? Hol a cél?",
                        "Ujjaddal végigmész — még nem írsz.",
                        "Leírod: FEL, FEL, JOBB…",
                        "Ellenőrzöd: fal? Kimaradt lépés?",
                    ],
                },
            ],
            "practice": {
                "intro": "A három rács: o28_a.png, o28_b.png, o28_c.png a tananyag mappában.",
                "tasks": [
                    {"text": "A rács lépéssora:", "rows": 2},
                    {"text": "B rács lépéssora:", "rows": 2},
                    {"text": "C rács (plusz), ha kész vagy:", "rows": 2},
                ],
            },
        },
        {
            "n": 29,
            "title": "Lépésről lépésre — algoritmus",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "62–63. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_015",
            "goals": [
                "Érted: az algoritmus utasítások sora, ami célhoz visz.",
                "Hibás sorrendet javítasz.",
                "Hétköznapi algoritmust is írsz (fogmosás, öltözés).",
            ],
            "tools": "PPT, Word, rács vagy robot.",
            "timing": [
                ("0–10", "Algoritmus szó. Példa: tesó öltöztetése rossz sorrendben."),
                ("10–20", "NKP rajzos algoritmusok, ha megy."),
                ("20–38", "Gyakorló: javítsd a hibás sort + extra."),
                ("38–45", "Zárás."),
            ],
            "links": [
                ("NKP – rajzos algoritmusok", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_015"),
            ],
            "ppt_lead": "Ha a sorrend rossz, a cél nem jön össze — még jó utasításokkal sem.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Ugyanazok a lépések",
                    "left": ("Jó sorrend", "Zokni, cipő. A cipő ráfér a zoknira."),
                    "right": ("Rossz sorrend", "Cipő, zokni. Nem működik. Az utasítások jók voltak, a sorrend nem."),
                },
                {
                    "kind": "list",
                    "title": "Ma ezt javítod",
                    "items": [
                        "Kapott lépéssor: egy lépés fölösleges vagy csere.",
                        "Átírod a sárga mezőbe a javított sort.",
                        "Ellenőrzöd a rácson ujjal.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {
                        "text": "Hibás sor: FEL, FEL, JOBB, FEL, BAL. A célhoz a helyes: FEL, FEL, JOBB, JOBB. Mi volt a hiba? Írd a javított sort is.",
                        "rows": 2,
                    },
                    {"text": "Írj algoritmust 4 lépésben: „megkenem a kenyeret”.", "rows": 4},
                ],
            },
            "extra": {
                "title": "Szókereső: algoritmus",
                "words": ["LEPES", "SORREND", "ROBOT", "HIBA", "CEL"],
                "grid": [
                    "SORRENDXXX",
                    "XXLEPESXXX",
                    "ROBOTXXXXX",
                    "XXXXHIBAXX",
                    "CELXXXXXXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                ],
            },
            "key": ["A hibás sorban FEL és BAL volt fölös / rossz. Javított: FEL, FEL, JOBB, JOBB."],
        },
        {
            "n": 30,
            "title": "Figyelj, mert ketten vannak!",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "64–65. oldal",
            "goals": [
                "Két útvonalat tervezel ugyanazon a rácson.",
                "Nem ütköznek: más mező, vagy más időpont.",
                "Ha nincs két robot: két szín a rácson.",
            ],
            "tools": "Háló, Word/PPT rács, 2 padlórobot ha van.",
            "timing": [
                ("0–8", "Két szereplő, egy pálya."),
                ("8–40", "Kétszínű rács: A kék, B piros."),
                ("40–45", "Egy ütközés megbeszélése."),
            ],
            "ppt_lead": "Két program. Egy pálya. Figyelni kell egymásra.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Két robot",
                    "items": [
                        ("A útja", "Start A → cél A. Kék nyilak."),
                        ("B útja", "Start B → cél B. Piros nyilak."),
                        ("Ütközés", "Ugyanaz a mező, ugyanakkor. Kerüld: kerülő vagy várakozás."),
                    ],
                },
            ],
            "practice": {
                "intro": "A rács: o30_racs.png. A kék Start/Cél, B piros.",
                "tasks": [
                    {"text": "A (kék) lépéssora:", "rows": 2},
                    {"text": "B (piros) lépéssora:", "rows": 2},
                    {"text": "Ütközött volna a két út? IGEN/NEM. Ha igen, hol?", "rows": 2},
                ],
            },
        },
        {
            "n": 31,
            "title": "Szenzorok és elágazás",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "66–67. oldal",
            "goals": [
                "Mondatban használod: HA … AKKOR …",
                "Érted: a szenzor adatot ad a környezetből.",
                "Rácson elágazást tervezel falnál.",
            ],
            "tools": "PPT, Word, robot ha van szenzora, különben szerepjáték a rácson.",
            "timing": [
                ("0–12", "Szenzor: fény, ütközés, vonal. HA–AKKOR."),
                ("12–38", "Gyakorló mondatok + rács."),
                ("38–45", "Zárás."),
            ],
            "ppt_lead": "A robot akkor fordul, HA falat érez.",
            "slides": [
                {
                    "kind": "idea",
                    "title": "Elágazás",
                    "text": "HA fal van előttem,\nAKKOR fordulok jobbra.\nKÜLÖNBEN megyek előre.",
                },
                {
                    "kind": "list",
                    "title": "Szenzor — példák",
                    "items": [
                        "Ütközés / tapintás: fal.",
                        "Fény: sötét vonal a pályán.",
                        "Nincs szenzor a gépteremben? Te vagy a szenzor: ha a következő mező sötét, fordulj.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Egészítsd ki: HA a következő mező fal, AKKOR …", "rows": 1},
                    {"text": "Írj egy saját HA–AKKOR mondatot (nem robot: pl. HA csengetnek, AKKOR…).", "rows": 2},
                    {"text": "A rácson hol van elágazás? Egy mondat.", "rows": 2},
                ],
            },
        },
        {
            "n": 32,
            "title": "Pont, mint egy kirakós — blokkok",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "68–69. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_016",
            "goals": [
                "Érted: a blokk egy utasítás, összekapcsolható.",
                "Scratchben sapka + mozgás (zöld zászló).",
                "Ha a Scratch nem megy: Code.org vagy Word-blokkok.",
            ],
            "tools": "PPT, Scratch (scratch.mit.edu, fiók nélkül), Code.org tartalék, Word.",
            "timing": [
                ("0–10", "Blokk = kirakós darab. Scratch: sapka az Eseményeknél."),
                ("10–18", "Tanári bemutató: zöld zászló NEM megy, ha nincs sapka."),
                ("18–40", "Diák: macska menjen 50 lépést. Fájl: letöltés .sb3 a saját mappába, vagy képernyőkép."),
                ("40–45", "Mentés / letöltés."),
            ],
            "notes": "A tanár döntése: Scratch lehetséges. Fiók nélkül, Fájl → Töltsd le. 16 év alatt szülői engedély a közösséghez — ma nem kell közösség. Code.org Express 1. lecke tartalék.",
            "links": [
                ("Scratch szerkesztő", "https://scratch.mit.edu/create"),
                ("NKP – kódjátékok", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_03_016"),
                ("Code.org Express 1. lecke", "https://studio.code.org/s/express-2023/lessons/1/levels/1"),
            ],
            "ppt_lead": "A zöld zászló csak a sapkás oszlopot indítja.",
            "slides": [
                {
                    "kind": "steps",
                    "title": "Scratch — első oszlop",
                    "steps": [
                        "Létrehozás a scratch.mit.edu-n. Magyar nyelv az oldal alján.",
                        "Események: amikor a zöld zászlóra kattintanak — ez a sapka.",
                        "Mozgás: menj 50 lépést — a sapka ALÁ, hézag nélkül.",
                        "A zászló a PÁLYA felett van. A macska jobbra lép.",
                    ],
                },
                {
                    "kind": "two",
                    "title": "Ha elakadtál",
                    "left": ("Nem mozdul", "Nincs sapka, vagy nem kattant össze. Kattints magára a kék blokkra: ha akkor mozdul, a zászlóé a hiba."),
                    "right": ("Nincs Scratch", "Code.org Frozen / Express, vagy a Wordben sárga cellák: 1. sapka 2. menj 3. fordulj."),
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Scratchen, Code.org-on vagy Wordben dolgoztál?", "rows": 1},
                    {"text": "Írd le a blokkjaid sorrendjét magyarul.", "rows": 3},
                    {"text": "Ha .sb3-at töltöttél le: a fájl neve. Ha nem: írd, hogy „nincs letöltés”.", "rows": 1},
                ],
            },
        },
        {
            "n": 33,
            "title": "Kódolj blokkokkal!",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "70–71. oldal",
            "goals": [
                "Célhoz viszed a szereplőt: ismétlés blokk.",
                "Ugyanaz a környezet, mint a 32. órán.",
                "Egy kötelező és egy plusz feladat.",
            ],
            "tools": "Scratch vagy Code.org (Frozen, Minecraft, Star Wars blokk), Word tartalék.",
            "timing": [
                ("0–6", "Ismételd 4-szer: menj 20 lépést."),
                ("6–38", "Kötelező: menj a célhoz. Plusz: fordulj és gyere vissza."),
                ("38–45", "Letöltés / képernyő."),
            ],
            "links": [
                ("Code.org Frozen 1", "https://studio.code.org/s/frozen/lessons/1/levels/1"),
                ("Code.org Minecraft", "https://studio.code.org/s/mc/lessons/1/levels/1"),
                ("Code.org Star Wars blokkok", "https://studio.code.org/s/starwarsblocks/lessons/1/levels/1"),
                ("Scratch", "https://scratch.mit.edu/create"),
            ],
            "ppt_lead": "Az ismétlés blokk a másolás helyett van: kevesebb darab, ugyanaz a mozgás.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Ma ez a feladat",
                    "items": [
                        ("Kötelező", "Ismételd 4-szer: menj 30 lépést. A macska messzebb jut."),
                        ("Plusz", "Utána fordulj 90-et, ismételd 4-szer újra."),
                        ("Code.org", "Ha a tanár azt nyitja: Frozen vagy Minecraft 1. pálya."),
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Hányszor ismételted a mozgást?", "rows": 1},
                    {"text": "A plusz feladatot megcsináltad? IGEN/NEM. Ha igen, mit.", "rows": 2},
                ],
            },
        },
        {
            "n": 34,
            "title": "Tesztelés + egyre több a robothoz",
            "topic": "VI. A robotika és a kódolás alapjai",
            "tk": "72–73. oldal",
            "goals": [
                "Futtatod a programot, megkeresed a hibát, javítod.",
                "Egy mondat: mit javítottam.",
                "Összekötöd: robot = utasítás + teszt.",
            ],
            "tools": "Ugyanaz mint 32–33, Word tesztlap.",
            "timing": [
                ("0–8", "Teszt = kipróbálás, nem dolgozatjegy."),
                ("8–35", "A tegnapi program futtatása, hibajavítás."),
                ("35–45", "Gyakorló mondat + tankönyv „egyre több infó” szóbeli."),
            ],
            "ppt_lead": "A tesztelés: futtatom, nézem, javítom. Nem szégyen a hiba.",
            "slides": [
                {
                    "kind": "steps",
                    "title": "Három kör",
                    "steps": [
                        "Futtasd (zöld zászló / Code.org Run).",
                        "Hol tért el a céltól?",
                        "Egy blokkot cserélj. Futtasd újra.",
                        "Írd le a gyakorlóba: mit javítottál.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Mi volt a hiba? Egy mondat.", "rows": 2},
                    {"text": "Mit javítottál?", "rows": 2},
                    {"text": "Második futtatásra jó lett? IGEN/NEM.", "rows": 1},
                ],
            },
        },
        {
            "n": 35,
            "title": "Projekt tervezése",
            "topic": "VII. Év végi projekt",
            "tk": "74–77. oldal (komplex feladat) + saját projekt",
            "assess": "projekt",
            "goals": [
                "Választasz témát: öko, iskola, hobby.",
                "Kitöltöd a tervlapot: 3 dia/oldal, eszköz.",
                "Ismered az értékelési szempontokat.",
            ],
            "tools": "Háló, Word tervlap. A szempontsor a tanári PPT-n és a lapon.",
            "timing": [
                ("0–10", "Szempontok. Példák: 3 diás mini-mese, öko plakát, rácsos program leírása."),
                ("10–40", "Tervlap. Tanár egyeztet, aki elakad."),
                ("40–45", "Mentés. Holnap megvalósítás."),
            ],
            "eval": "A 35–36. óra együtt adja a projektjegyet: terv + kész munka + 1 perces bemutató.",
            "ppt_lead": "Először a terv, aztán a gép. Két óra, egy munka.",
            "slides": [
                {
                    "kind": "list",
                    "title": "Amit a bíráló nézni fog",
                    "items": [
                        "Van címe és három része.",
                        "A választott program illik a feladathoz.",
                        "A fájl a saját mappában van, olvasható névvel.",
                        "1 percben el tudod mondani, mit csináltál.",
                    ],
                },
                {
                    "kind": "cards",
                    "title": "Témaötletek",
                    "items": [
                        ("Öko", "Üdvözlőlap / fotó / 3 diás „óvd a fát”."),
                        ("Iskola", "Egy napunk 3 képben."),
                        ("Kód", "Scratch-macska célhoz + 3 mondatos magyarázat Wordben."),
                    ],
                },
            ],
            "practice": {
                "intro": "Ez a tervlap. Holnap ebből dolgozol.",
                "tasks": [
                    {"text": "A projekted címe:", "rows": 1},
                    {"text": "Melyik program(ok)? Paint / Word / PowerPoint / Scratch / Excel", "rows": 1},
                    {"text": "A három rész (dia vagy lépés) röviden:", "rows": 3},
                    {"text": "Kivel dolgozol? (egyedül / párban, keresztnév)", "rows": 1},
                ],
            },
        },
        {
            "n": 36,
            "title": "Megvalósítás és bemutató",
            "topic": "VII. Év végi projekt",
            "tk": "komplex feladat + bemutató",
            "assess": "projekt",
            "goals": [
                "Elkészül a munka a terv szerint.",
                "Mentés a saját mappába.",
                "Kb. 1 percben bemutatod a kivetítőn.",
            ],
            "tools": "Háló, a választott szoftver, projektor, értékelőlap a tanárnál.",
            "timing": [
                ("0–25", "Készre dolgozás. Tanár technikai segítség, nem megcsinálja."),
                ("25–43", "Bemutatók: 1 perc / munka. Sorrend a tanári listán."),
                ("43–45", "Zárás, gratuláció, fájlok bent hagyása."),
            ],
            "notes": "Ha kevés a gép/idő: 6–8 bemutató, a többi a tanár gépén nézi utána. Értékelőlapot a diák nem tölti jeggyel — a tanár.",
            "eval": "Projektjegy: terv (35.) + kész termék + bemutató. Sáv ugyanaz, mint a dolgozatnál, holisztikusan.",
            "ppt_lead": "Ma készül el, és megmutatod. Egy perc: cím, mit csináltál, mit tanultál.",
            "slides": [
                {
                    "kind": "list",
                    "title": "A bemutató 1 perce",
                    "items": [
                        "Mondd a címet.",
                        "Mutasd a 3 részt (dia / kép / program).",
                        "Egy mondat: mi volt nehéz, mit javítottál.",
                        "Köszönöm. A következő jön.",
                    ],
                },
                {
                    "kind": "idea",
                    "title": "Mentés",
                    "text": "4dk_o36_vezeteknev_keresztnev\n+ a PowerPoint / Scratch / kép mellé.\nNincs munka a tananyag mappában.",
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "A kész fájl(ok) neve:", "rows": 2},
                    {"text": "A bemutatón ezt mondom (3 rövid mondat, előre leírhatod):", "rows": 3},
                ],
            },
            "key": [
                "Terv 3, termék 5, bemutató 2 pont — 10-es skála, átváltás a szokott sávra.",
            ],
        },
    ]
