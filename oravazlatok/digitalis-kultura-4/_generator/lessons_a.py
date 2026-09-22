"""1–12. óra"""


def all_lessons():
    return [
        {
            "n": 1,
            "title": "Ismételjünk!",
            "topic": "I. A digitális világ körülöttünk",
            "tk": "6–7. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/",
            "goals": [
                "Felidézed: digitális eszköz, alkalmazás (applikáció), adat.",
                "Bejelentkezel, megtalálod a tananyag- és a saját mappádat.",
                "A gyakorlóban a fogalom mellé betűt írsz: A, B vagy C.",
            ],
            "tools": "Hálózati meghajtó, tanári PPT, Word gyakorló, Windows, tankönyv 6–7. o.",
            "timing": [
                ("0–8", "Teremrend, bejelentkezés, mappák. PPT 1–2. dia."),
                ("8–18", "Három fogalom: eszköz, alkalmazás, adat. Tankönyv kérdései."),
                ("18–28", "Kivetítő: LearningApps / Wordwall — párosítás, ha a net megy."),
                ("28–42", "Gyakorló Word: másolás, név, A/B/C betű a sárga mezőbe."),
                ("42–45", "Mentés ellenőrzése, összefoglaló 3 mondat."),
            ],
            "notes": "Első óra: a hálózati rend a lényeg. A gyakorló betűs: a sárga cellába csak A, B vagy C kell. SNI: a tanár másolja a fájlt, a diák a betűt gépeli; az 1. feladat első 8 sora elég.",
            "links": [
                ("LearningApps – digitális eszközök párosítása", "https://learningapps.org/26033299"),
                ("LearningApps – csoportosítás", "https://learningapps.org/26184716"),
                ("Wordwall – szabályok a gépteremben", "https://wordwall.net/hu/resource/36502377"),
                ("NKP – bejelentkezés / kijelentkezés", "https://www.nkp.hu/feladat/megjelenites/26342780118"),
                ("Fási Erika – ismétlő Genially", "https://view.genial.ly/630eeb9c8e93c30018b0427b"),
            ],
            "hw": "Szorgalmi: írd füzetbe 3 digitális eszközt, amit otthon használtál a héten.",
            "ppt_lead": "A digitális világot már ismered. Ma a géptermi rendet és a mappáidat rakjuk helyre.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Három szó, ami kell minden órán",
                    "items": [
                        ("Digitális eszköz", "Gép, tablet, telefon, nyomtató — ami adattal dolgozik."),
                        ("Alkalmazás (applikáció)", "A program, amivel dolgozol: Word, Paint, böngésző."),
                        ("Adat", "Szöveg, kép, videó, a dolgozatod — amit az eszköz tárol vagy mutat."),
                    ],
                },
                {
                    "kind": "steps",
                    "title": "Így dolgozunk a hálózaton",
                    "steps": [
                        "Bejelentkezés a saját azonosítóddal.",
                        "Megnyitod a [TANANYAG-MAPPA] mappát — ide csak másolsz, ide nem írsz.",
                        "A fájlt bemásolod a [SAJÁT-MAPPA] mappádba.",
                        "Ott dolgozol, és oda is mented.",
                    ],
                },
                {
                    "kind": "list",
                    "title": "A gyakorlóban csak betűt írsz",
                    "items": [
                        "Olvasd el: A = digitális eszköz, B = alkalmazás, C = adat.",
                        "A fogalom melletti sárga mezőbe írd a betűt.",
                        "Nem kell mondatot írni. Egy betű elég.",
                        "Példa: tablet → A, mert megfogható eszköz.",
                    ],
                },
                {
                    "kind": "idea",
                    "title": "Egy szabály az egész évre",
                    "text": "A tananyag mappában a minta van.\nA saját mappádban a te munkád.",
                },
            ],
            "takeaways": [
                "Digitális eszközzel adatot kezelünk.",
                "Mindig a saját mappában dolgozunk.",
                "A fájlnévben a neved is szerepel.",
            ],
            "ppt_practice": [
                "Másold a fájlt a [TANANYAG-MAPPA] mappából a [SAJÁT-MAPPA] mappádba.",
                "A fogalom mellé a sárga mezőbe írd: A, B vagy C.",
                "Mentés: 4dk_o01_vezeteknev_keresztnev.docx",
            ],
            "practice": {
                "intro": "A sárga mezőbe csak egy betűt írj (A, B vagy C). Nem kell mondat, nem kell nyomtatni.",
                "tasks": [
                    {
                        "kind": "choice",
                        "text": "Írd a sárga mezőbe a betűt. Példa: tablet = A, mert digitális eszköz. (A tablet a listában is szerepel, azt is te írod.)",
                        "choices": [
                            ("A", "digitális eszköz"),
                            ("B", "alkalmazás (applikáció)"),
                            ("C", "adat"),
                        ],
                        "items": [
                            ("tablet", "A"),
                            ("Word", "B"),
                            ("osztályfénykép a mappában", "C"),
                            ("számítógép", "A"),
                            ("Paint", "B"),
                            ("egy e-mail szövege", "C"),
                            ("okostelefon", "A"),
                            ("böngésző", "B"),
                            ("videó a telefonon", "C"),
                            ("nyomtató", "A"),
                            ("játékprogram", "B"),
                            ("a dolgozatod a saját mappádban", "C"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "text": "Hová tartozik a mondat? Írd a betűt a sárga mezőbe.",
                        "item_header": "Mondat",
                        "choices": [
                            ("A", "tananyag-mappa"),
                            ("B", "saját mappa"),
                        ],
                        "items": [
                            ("Innen másolom a mintafájlt.", "A"),
                            ("Ide mentem a munkámat.", "B"),
                            ("Ide nem írok bele, csak másolok.", "A"),
                            ("Itt dolgozom órán.", "B"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "text": "Melyik program? Írd a betűt a sárga mezőbe.",
                        "item_header": "Mire való",
                        "choices": [
                            ("A", "Word"),
                            ("B", "Paint"),
                            ("C", "böngésző"),
                        ],
                        "items": [
                            ("Fogalmazást írunk benne.", "A"),
                            ("Rajzolunk benne.", "B"),
                            ("Honlapot nézünk vele.", "C"),
                        ],
                    },
                ],
            },
            "key": [
                "A gyakorló betűs. 1. feladat: A eszköz, B alkalmazás, C adat.",
                "2. feladat: tananyag = minta, csak másolás; saját = ide dolgozom és mentek.",
                "3. feladat: Word szöveg, Paint rajz, böngésző honlap.",
            ],
        },
        {
            "n": 2,
            "title": "Nem mind arany, ami digitális",
            "topic": "I. A digitális világ körülöttünk",
            "tk": "8–9. oldal",
            "goals": [
                "Megkülönbözteted az analóg és a digitális megoldást.",
                "Mondasz egy előnyt és egy hátrányt.",
                "Eldöntöd: erre a feladatra kell-e digitális eszköz.",
            ],
            "tools": "PPT, Word, tantermi tárgyak (óra, könyv, tábla), tankönyv 8–9. o.",
            "timing": [
                ("0–7", "Cím: a közmondás. PPT kártyák."),
                ("7–18", "Közös példák: papír térkép vs. GPS, könyv vs. e-könyv."),
                ("18–28", "Wordwall előny–hátrány, ha megy a net."),
                ("28–42", "Gyakorló Word + extra szókereső, ha kész."),
                ("42–45", "3 mondat: nem mindig a digitális a jobb."),
            ],
            "notes": "Ne moralizálj a telefon ellen. A lényeg a mérlegelés. Extra: 2. óra szókereső.",
            "links": [
                ("Wordwall – előny vagy hátrány", "https://wordwall.net/play/36723/584/917"),
                ("Wordwall – mit tudsz a digitális eszközökről", "https://wordwall.net/play/36368/345/210"),
                ("LearningApps – modern iskola", "https://learningapps.org/6620260"),
            ],
            "hw": "Otthon: egy helyzet, amikor papír volt a jobb. Egy mondat a füzetbe.",
            "ppt_lead": "Ha valami digitális, még nem biztos, hogy jobb is.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Kétféle megoldás",
                    "left": ("Analóg", "Papír térkép, nyomtatott könyv, falióra, füzet.\nNincs töltés, nincs jelszó."),
                    "right": ("Digitális", "GPS, e-könyv, okosóra, Word.\nGyors, kereshető — de kell áram és figyelem."),
                },
                {
                    "kind": "list",
                    "title": "Mikor éri meg a digitális?",
                    "items": [
                        "Ha gyorsan kell információ (menetrend, időjárás).",
                        "Ha sokszor javítanád a szöveget.",
                        "Ha a papír egyszerűbb: bevásárlólista 4 tételre, rövid üzenet a szomszédnak.",
                        "Ha zavar a fény, a hang vagy a függés — tedd le.",
                    ],
                },
            ],
            "takeaways": [
                "Digitális nem egyenlő értékes.",
                "Mindig van előny és hátrány.",
                "Te döntöd el, melyik eszközt kéred segítségül.",
            ],
            "practice": {
                "intro": "Ne karikázz: írj mondatokat.",
                "tasks": [
                    {
                        "text": "Írj egy helyzetet, amikor a digitális eszköz segít. Miért?",
                        "rows": 2,
                    },
                    {
                        "text": "Írj egy helyzetet, amikor jobb a papír vagy a beszélgetés. Miért?",
                        "rows": 2,
                    },
                    {
                        "text": "Egészítsd ki: „Nem mind arany, ami digitális” — szerinted mit jelent? Egy mondat.",
                        "rows": 2,
                    },
                ],
            },
            "extra": {
                "title": "Szókereső: analóg vagy digitális",
                "words": ["ANALOG", "DIGITALIS", "ELONY", "HATRANY", "TERKEP", "GPS"],
                "grid": [
                    "ANALOGXGPS",
                    "QELONYTREP",
                    "DIGITALISK",
                    "HATRANYUMV",
                    "TERKEPABCD",
                    "XXXXGPSXXX",
                    "ELONYXXXXX",
                    "ABCDEFGHIJ",
                ],
            },
        },
        {
            "n": 3,
            "title": "Online tanulás, digitális tananyagok",
            "topic": "I. A digitális világ körülöttünk",
            "tk": "10–11. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_02_012",
            "goals": [
                "Megnevezed, honnan tanulhatsz: tanár, tankönyv, digitális tananyag.",
                "Egy tanári linket megnyitsz, nem keresel szabadon.",
                "Begépeled a forrás nevét.",
            ],
            "tools": "PPT, böngésző (tanári link), Word, háló, NKP.",
            "timing": [
                ("0–8", "Honnan tanulunk? PPT kártyák."),
                ("8–20", "Tanár megnyitja az NKP leckét. Közösen: mi a tananyag, mi a játék."),
                ("20–28", "Egy LearningApps — informatika alapfogalmak."),
                ("28–42", "Gyakorló: forrás neve, mire jó az online tananyag."),
                ("42–45", "Zárás: nem minden oldal tananyag."),
            ],
            "notes": "Nincs szabad Google. Egy megadott cím. OkosDobozon nincs külön digitális kultúra tantárgy — ha mégis használod, magyar/matek gyakorló maradhat 5 percre, nem ez a tananyag.",
            "links": [
                ("NKP – Segítünk a tanulásban", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_02_012"),
                ("NKP – a számítógép részei", "https://www.nkp.hu/feladat/megjelenites/26388565971"),
                ("LearningApps – informatika alapfogalmak", "https://learningapps.org/watch?v=pguks9h0k23"),
                ("OkosDoboz – gyakorló (más tantárgy, opcionális)", "https://www.okosdoboz.hu/"),
            ],
            "ppt_lead": "Online is lehet tanulni — de csak megbízható tananyagból.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Három hely, ahonnan tanulunk",
                    "items": [
                        ("Tanár", "Magyaráz, kérdez, javít. Ő látja, hol tartasz."),
                        ("Tankönyv", "OH-DIG04TA. Ugyanaz mindenkinek, lapozható."),
                        ("Digitális tananyag", "NKP, OkosDoboz, LearningApps. Kell net és figyelem."),
                    ],
                },
                {
                    "kind": "steps",
                    "title": "Ma így nyitunk oldalt",
                    "steps": [
                        "A tanár kivetíti a címet, vagy beírja a csevegőbe / táblára.",
                        "Te bemásolod a címsorba. Nem keresel mást.",
                        "Megnézed: ez tananyag vagy játék?",
                        "A forrás nevét beírod a gyakorlóba.",
                    ],
                },
            ],
            "takeaways": [
                "A neten tananyag és játék is van.",
                "Ma csak a tanár által adott címet nyitjuk.",
                "Mindig megmondjuk, honnan jött az infó.",
            ],
            "practice": {
                "tasks": [
                    {"text": "Írd le a mai online tananyag vagy játék nevét (ahogy a tanár megmutatta).", "rows": 1},
                    {"text": "Miben más a tankönyv, mint egy internetes játék? Egy mondat.", "rows": 2},
                    {"text": "Miért nem keresünk ma szabadon a neten? Egy mondat.", "rows": 2},
                ],
            },
        },
        {
            "n": 4,
            "title": "Ismételjünk! Digitális eszközök",
            "topic": "II. A digitális eszközök használata",
            "tk": "12–13. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_01_001",
            "goals": [
                "Megkülönbözteted a hardvert és a szoftvert.",
                "Példát mondasz bemenetre és kimenetre.",
                "Párosítasz gépeléssel, nem húzással.",
            ],
            "tools": "PPT, Word, valódi egér/billentyűzet a tanári asztalon, tankönyv 12–13. o.",
            "timing": [
                ("0–10", "Tárgyak: ez hardver. A Word a gépen: szoftver."),
                ("10–22", "LearningApps hardver–szoftver, ha van net."),
                ("22–40", "Gyakorló: gépelős párosítás."),
                ("40–45", "Összefoglaló."),
            ],
            "notes": "Word 2007: nincs húzásos párosítás. A diák beírja: egér = hardver.",
            "links": [
                ("NKP okostankönyv – eszközök", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_01_001"),
                ("LearningApps – eszközök, amiket ismerek", "https://learningapps.org/26688802"),
                ("LearningApps – párosítás", "https://learningapps.org/20740423"),
                ("Wordwall – gép bekapcsolása", "https://wordwall.net/play/34012/465/487"),
                ("NKP feladat – bekapcsolás", "https://www.nkp.hu/feladat/megjelenites/26360680932"),
            ],
            "ppt_lead": "A gép: vas és program. Mindkettő kell.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Hardver és szoftver",
                    "left": ("Hardver", "Amit megfoghatsz: egér, billentyűzet, monitor, pendrive, nyomtató."),
                    "right": ("Szoftver", "Amit nem fogsz meg: Windows, Word, Paint, böngésző, játék."),
                },
                {
                    "kind": "cards",
                    "title": "Adat útja",
                    "items": [
                        ("Bemenet", "Te adod: billentyűzet, egér, mikrofon, szkenner."),
                        ("Feldolgozás", "A gép belseje dolgozik az adattal."),
                        ("Kimenet", "Te kapod: kép a monitoron, hang, nyomtatás."),
                    ],
                },
            ],
            "takeaways": [
                "Hardver = eszköz, szoftver = program.",
                "Bemenet: beírod. Kimenet: megjelenik.",
                "A kettő együtt dolgozik.",
            ],
            "practice": {
                "tasks": [
                    {
                        "text": "Írd a szó után: HARDVER vagy SZOFTVER. Szavak: egér, Word, monitor, Paint, pendrive, böngésző.",
                        "rows": 3,
                    },
                    {
                        "text": "Az egér bemenet vagy kimenet? A hangszóró? Írj egy-egy mondatot.",
                        "rows": 2,
                    },
                ],
            },
            "key": [
                "egér, monitor, pendrive = hardver; Word, Paint, böngésző = szoftver.",
                "egér = bemenet; hangszóró = kimenet.",
            ],
        },
        {
            "n": 5,
            "title": "A digitális eszközök és az adat",
            "topic": "II. A digitális eszközök használata",
            "tk": "14–15. oldal",
            "goals": [
                "Elmondod, mi a fájl és mi a mappa.",
                "Felismered a .docx és a .jpg végét.",
                "Az Intézőben megmutatod a saját mappádat.",
            ],
            "tools": "Rövid órai PPT + 4dk_o05_kiterjesztesek.pptx, Intéző, Word, háló (o05/kiterjesztesek minták).",
            "timing": [
                ("0–8", "Adat vs. információ — egy mondat, 4. o. szinten."),
                ("8–20", "Kiterjesztés PPT (családok + programok). Intézőben a mintafájlok."),
                ("20–32", "Gyakorló: LearningApps kiterjesztés-csoportosítás, ha megy a net."),
                ("32–42", "Word gyakorló (betűs, ha nincs net / aki kész). Extra szókereső."),
                ("42–45", "Zárás. Ügyesek: zip-okosság tanári demó."),
            ],
            "notes": "Kivetítő: 4dk_o05_kiterjesztesek.pptx. Minták: halozat/o05/kiterjesztesek/. Gyakorló neten: LearningApps 6636364 (a .ppt ott a szöveges csoportba megy — mondd el). Nincs net: a Word 4. feladata. Zip-okosság másolaton. Win10 társítást elég a tanári gépen mutatni. Bit/bájt: a bájt egy betűnyi adat.",
            "links": [
                ("LearningApps – kiterjesztések csoportosítása", "https://learningapps.org/6636364"),
                ("LearningApps – hardver/szoftver", "https://learningapps.org/3860781"),
                ("LearningApps – perifériák csoportosítása", "https://learningapps.org/5926921"),
                ("LearningApps – akasztófa, perifériák", "https://learningapps.org/8062371"),
            ],
            "ppt_lead": "Az adat fájlban lakik. A fájl mappában lakik.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Három név, amit az Intézőben látsz",
                    "items": [
                        ("Fájl", "Egy munka: dolgozat.docx, foto.jpg."),
                        ("Mappa", "Doboz a fájloknak. Lehet benne másik mappa is."),
                        ("Kiterjesztés", "A pont utáni rész: .docx = Word, .jpg = kép, .pptx = bemutató."),
                    ],
                },
                {
                    "kind": "idea",
                    "title": "Adat és információ",
                    "text": "Adat: 12.\nInformáció: 12 fok van kint.\nA szám önmagában adat; a jelentése információ.",
                },
            ],
            "ppt_practice": [
                "Ha megy a net: LearningApps — kiterjesztések csoportosítása.",
                "https://learningapps.org/6636364",
                "Ha nincs net: a sárga mezőbe írd a betűt (4. feladat).",
            ],
            "practice": {
                "intro": "A sárga mezőkbe írj. A 4. feladatban csak betű kell (A–D). Ha van net, a tanár a LearningApps-et is megnyitja.",
                "tasks": [
                    {"text": "Melyik program nyitja a .docx fájlt? És a .jpg fájlt?", "rows": 2},
                    {"text": "Írd le a saját mappád nevét úgy, ahogy az Intézőben látod. (Nem kell a teljes útvonal, csak a mappa neve.)", "rows": 1},
                    {"text": "Miért nem jó minden fájlt az Asztalra tenni? Egy mondat.", "rows": 2},
                    {
                        "kind": "choice",
                        "text": "Kiterjesztések. Írd a sárga mezőbe a betűt. (Netes párja: LearningApps 6636364.)",
                        "choices": [
                            ("A", "szöveg / dokumentum"),
                            ("B", "kép"),
                            ("C", "hang vagy film"),
                            ("D", "program"),
                        ],
                        "items": [
                            (".docx", "A"),
                            (".jpg", "B"),
                            (".mp3", "C"),
                            (".exe", "D"),
                            (".txt", "A"),
                            (".png", "B"),
                            (".mp4", "C"),
                            (".bat", "D"),
                        ],
                    },
                ],
            },
            "extra": {
                "title": "Szókereső: fájl és mappa",
                "words": ["ADAT", "FAJL", "MAPPA", "DOCX", "JPG", "INTEZO"],
                "grid": [
                    "ADATXXXXXX",
                    "XFAJLXXXXX",
                    "XXMAPPAXXX",
                    "XXXDOCXXXX",
                    "XXXDOCXJPG",
                    "INTEZOXXXX",
                    "JPGXXXXXXX",
                    "XXXXXXXXXX",
                ],
            },
            "key": [
                ".docx = Word; .jpg = Fényképek / Paint.",
                "Asztal: hamar káosz lesz, nehéz megtalálni.",
                "4. feladat: A szöveg, B kép, C hang/film, D program.",
                "LearningApps: https://learningapps.org/6636364 — a .ppt ott szöveges.",
            ],
        },
        {
            "n": 6,
            "title": "Nézzünk bele! Hová lesz az adat?",
            "topic": "II. A digitális eszközök használata",
            "tk": "16–17. oldal",
            "goals": [
                "Megnevezed: processzor, memória, tárhely — mire valók, egy-egy mondatban.",
                "Érted, miért lehet lassú a gép.",
                "Nem szétszedünk gépet: ábrát nézünk.",
            ],
            "tools": "PPT ábra, Word, NKP videó / média ha megy. Opcionális: régi pendrive, CD a tanári asztalon.",
            "timing": [
                ("0–12", "PPT: három rész. Hasonlat: agy, asztal, szekrény."),
                ("12–22", "NKP: számítógép belülről, ha a net megy."),
                ("22–28", "Wordwall kvíz vagy NKP „mi micsoda”."),
                ("28–42", "Gyakorló Word."),
                ("42–45", "Zárás."),
            ],
            "notes": "Hasonlat: processzor = szakács, memória = konyhapult (ami épp készül), tárhely = spájz (ami megmarad kikapcsolás után is).",
            "links": [
                ("NKP – a gép belülről (média)", "https://www.nkp.hu/media/megtekint/58656066443"),
                ("NKP – mi micsoda a számítógépen", "https://www.nkp.hu/feladat/megjelenites/26342780160"),
                ("NKP – beviteli / kiviteli", "https://www.nkp.hu/feladat/megjelenites/26355206208"),
                ("Prezi – laptop felépítése", "https://prezi.com/k33etjcq63io/a-laptop-felepitese/"),
                ("Wordwall – informatika kvíz", "https://wordwall.net/play/29382/260/408"),
            ],
            "ppt_lead": "Az adatnak útja van: bejön, feldolgozzák, eltárolják.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Három hely az adatnak",
                    "items": [
                        ("Processzor", "Ő számol. Gyorsan dolgozik. Olyan, mint a szakács."),
                        ("Memória", "Amit éppen csinálsz. Kikapcsoláskor kiürül. Olyan, mint a pult."),
                        ("Tárhely", "Ide mented. Kikapcsolás után is megmarad. Olyan, mint a spájz."),
                    ],
                },
                {
                    "kind": "list",
                    "title": "Miért lehet lassú a gép?",
                    "items": [
                        "Túl sok program van megnyitva egyszerre.",
                        "A tárhely majdnem tele van.",
                        "Régi, lassú tárhely (vagy töredezett lemez).",
                        "Ezért mentünk és bezárjuk, ami nem kell.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "A három szó: processzor, memória, tárhely. Melyik marad meg kikapcsolás után?", "rows": 1},
                    {"text": "Miért kell menteni, mielőtt kikapcsolod a gépet? Egy mondat.", "rows": 2},
                    {"text": "Írj egy okot, amiért lassú lehet a gép.", "rows": 1},
                ],
            },
            "key": ["Tárhely marad meg.", "Mentés nélkül a memória tartalma elvész."],
        },
        {
            "n": 7,
            "title": "Ne veszítsd el! Mentsd!",
            "topic": "II. A digitális eszközök használata",
            "tk": "18–19. oldal",
            "assess": "gyakorlati",
            "goals": [
                "Mentés másként a saját mappába.",
                "Helyes fájlnév: 4dk_o07_vezeteknev_keresztnev.",
                "Ellenőrzöd, hogy a fájl ott van-e.",
            ],
            "tools": "Háló, Word, Intéző. Nincs extra játék — ez számonkérés.",
            "timing": [
                ("0–8", "PPT: Mentés és Mentés másként. Fájlnév szabály."),
                ("8–15", "Tanári bemutató kivetítőn, hangosan."),
                ("15–40", "Mindenki önállóan: másol, kitölt, ment másként, ellenőriz."),
                ("40–45", "Tanár sorban nézi az Intézőt / a saját mappákat."),
            ],
            "notes": "GYAKORLATI ÉRTÉKELÉS. Jegy: megvan-e a fájl a saját mappában, jó-e a név, van-e 3 kitöltött sárga mező. SNI: a tanár segíthet a Mentés másként ablakban, a tartalom a diáké.",
            "eval": "Gyakorlati jegy. Szempontok a tanári kulcsban. 91–100% = 5; 75–90% = 4; 63–74% = 3; 51–62% = 2; 50% alatt = 1.",
            "links": [
                ("NKP – eszközök és tárolók", "https://www.nkp.hu/feladat/megjelenites/26985525500"),
                ("NKP – mi van az Asztalon", "https://www.nkp.hu/feladat/megjelenites/26985256985"),
            ],
            "ppt_lead": "Ha nincs elmentve, nincs kész.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Két mentés",
                    "left": ("Mentés", "Ugyanoda, ugyanazon a néven. Ctrl+S. Gyors mentés munka közben."),
                    "right": ("Mentés másként", "Te választod a mappát és a nevet. Ezt használd ma."),
                },
                {
                    "kind": "steps",
                    "title": "A mai fájlnév",
                    "steps": [
                        "Kezdődik: 4dk_o07_",
                        "Aztán a vezetékneved kisbetűvel, ékezet nélkül.",
                        "Alsóvonás, aztán a keresztneved.",
                        "Vége: .docx   Példa: 4dk_o07_kovacs_anna.docx",
                    ],
                },
            ],
            "takeaways": [
                "Mentés másként: mappa + név.",
                "A névben nincs ékezet és szóköz.",
                "Ellenőrizd az Intézőben, ott van-e.",
            ],
            "ppt_practice": [
                "Másold a gyakorlót a saját mappádba.",
                "Töltsd ki a sárga mezőket.",
                "Fájl → Mentés másként → 4dk_o07_vezeteknev_keresztnev.docx",
                "Nézd meg az Intézőben, hogy ott van.",
            ],
            "practice": {
                "intro": "Ez gyakorlati munka. A mentés is a feladat része.",
                "tasks": [
                    {"text": "Írd le a mai dátumot.", "rows": 1},
                    {"text": "Írd le annak a mappának a nevét, ahová mentettél (csak a mappa neve).", "rows": 1},
                    {"text": "Írd le a fájlod nevét pontosan úgy, ahogy elmented.", "rows": 1},
                ],
            },
            "key": [
                "10 pont: fájl a saját mappában (4), helyes fájlnév (4), három sárga mező kitöltve (2).",
                "Hibás ékezet a névben: −1. Rossz mappa: −4.",
            ],
        },
        {
            "n": 8,
            "title": "Alkalmazások, amelyek megkönnyítik a tanulást",
            "topic": "II. A digitális eszközök használata",
            "tk": "20–21. oldal",
            "goals": [
                "Megmondod, melyik program mire való.",
                "Elindítod a Paintet, a Wordöt és a böngészőt, majd bezárod.",
                "Kiválasztod a feladathoz illő alkalmazást.",
            ],
            "tools": "PPT, Windows, Paint, Word, böngésző.",
            "timing": [
                ("0–10", "PPT: melyik mire."),
                ("10–22", "Közös: Start menü, három program indítása."),
                ("22–40", "Gyakorló: helyzet → program."),
                ("40–45", "Zárás."),
            ],
            "notes": "WordPad / Jegyzettömb csak említés. A 4.b-ben Word 2007 a szöveg.",
            "links": [
                ("LearningApps – WordPad ablak (ismétlés, ha van)", "https://learningapps.org/2707155"),
            ],
            "ppt_lead": "Nem a program a feladat. A feladathoz választunk programot.",
            "slides": [
                {
                    "kind": "cards",
                    "title": "Három program, három munka",
                    "items": [
                        ("Word", "Szöveg: cím, mondat, dolgozat."),
                        ("Paint", "Rajz, alakzat, kép javítása."),
                        ("Böngésző", "Tanári link, NKP, keresés — amikor szabad."),
                    ],
                },
                {
                    "kind": "list",
                    "title": "Indítás és bezárás",
                    "items": [
                        "Start menü vagy tálca ikon.",
                        "Dolgozol.",
                        "Mentés, ha kell.",
                        "Bezárás: X jobbra fent. Ami meg van nyitva, lassítja a gépet.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {
                        "text": "Melyik programot indítanád? a) üdvözlőlap rajza  b) 6 mondatos fogalmazás  c) tankönyvi feladat az NKP-n. Írd: helyzet = program.",
                        "rows": 3,
                    },
                    {"text": "Hogyan zársz be egy programot? Egy mondat.", "rows": 1},
                ],
            },
            "key": ["a) Paint  b) Word  c) böngésző"],
        },
        {
            "n": 9,
            "title": "Az adatból szöveg lesz",
            "topic": "II. A digitális eszközök használata",
            "tk": "22–23. oldal",
            "goals": [
                "Wordben címet, félkövért és igazítást használsz.",
                "Másolsz és beillesztesz.",
                "Írsz 4–6 mondatot, nem feladatlap-karikázást.",
            ],
            "tools": "Háló, Word, rövid PPT, opcionális: manonet.org gépelés ha marad idő.",
            "timing": [
                ("0–8", "PPT: cím, félkövér, másolás."),
                ("8–15", "Tanári bemutató: Ctrl+C, Ctrl+V, félkövér gomb."),
                ("15–40", "Saját szöveg a gyakorlóban / mintaszöveg átalakítása."),
                ("40–45", "Extra szókereső, ha kész. Mentés."),
            ],
            "notes": "A lényeg a saját mondat. Extra csak ha van 8 perc.",
            "links": [
                ("Gépelőgyakorló (szorgalmi, ha engedélyezett)", "https://manonet.org/hu/typewriter/"),
                ("NKP – az adatok tárolása", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_01_003"),
            ],
            "ppt_lead": "A gépelt szöveg akkor szép, ha van címe, és nem egyetlen tömeg.",
            "slides": [
                {
                    "kind": "steps",
                    "title": "Ma ezt csinálod a Wordben",
                    "steps": [
                        "Cím: nagyobb betű, félkövér.",
                        "Szöveg: 4–6 mondat az iskoládról vagy a kedvenc helyedről.",
                        "Egy szót jelölj ki, és tedd félkövérré.",
                        "Mentés a saját mappába.",
                    ],
                },
                {
                    "kind": "two",
                    "title": "Másolás",
                    "left": ("Kijelölés", "Egérrel húzod a szövegen, vagy Shift + nyíl."),
                    "right": ("Másol és beilleszt", "Ctrl+C, majd Ctrl+V. A Word 2007-ben a Főoldal szalagon is megtalálod."),
                },
            ],
            "practice": {
                "intro": "A sárga mezőbe írd a saját szövegedet. A cím legyen az első sor.",
                "tasks": [
                    {"text": "Írj címet, alatta 4–6 mondatot. Egy szó legyen félkövér (ha tudod a gombot).", "rows": 6},
                    {"text": "Melyik billentyűkkel másolsz? Írd le: Ctrl + ?", "rows": 1},
                ],
            },
            "extra": {
                "title": "Szókereső: a Word gombjai",
                "words": ["CIM", "FELKOVER", "MASOLAS", "WORD", "BEKEZDES"],
                "grid": [
                    "FELKOVERXX",
                    "WORDXXXXXX",
                    "MASOLASXXX",
                    "XXXXCIMXXX",
                    "BEKEZDESXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                    "XXXXXXXXXX",
                ],
            },
        },
        {
            "n": 10,
            "title": "Tanulj játszva + Dolgozat 1",
            "topic": "II. A digitális eszközök használata",
            "tk": "24–25. oldal",
            "assess": "dolgozat",
            "goals": [
                "Önállóan kitöltöd a dolgozatot a saját mappádban.",
                "Az I–II. témakör fogalmait betűvel jelölöd (A, B, C).",
                "Ha kész vagy és marad idő, egy online játék a kivetítőn.",
            ],
            "tools": "Háló, Word dolgozat. Extra külön fájl, nem a dolgozatban.",
            "timing": [
                ("0–5", "Rend, másolás, név a dolgozaton. Nincs súgás."),
                ("5–35", "Dolgozat. Tanár körbejár, SNI-nek extra idő / kevesebb feladat a lapon jelezve."),
                ("35–45", "Mentés. Akinek kész: NKP / LearningApps a kivetítőn, nem új jegy."),
            ],
            "notes": "DOLGOZAT. Betűs lap: a sárga cellába csak A, B vagy C. A játék a dolgozat UTÁN van, nem helyette. Titkosírás nincs. SNI: extra idő; az 1–3. feladat (14 pont) elég a jegyhez, ha lassú.",
            "eval": "Írásbeli jegy a kulcs szerint. 91–100% = 5; 75–90% = 4; 63–74% = 3; 51–62% = 2; 50% alatt = 1.",
            "links": [
                ("NKP – Segítünk a tanulásban (csak dolgozat után)", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_02_012"),
            ],
            "ppt_lead": "Ma megmutatod, amit az első tíz órában gyakoroltál.",
            "slides": [
                {
                    "kind": "list",
                    "title": "Dolgozat — így dolgozol",
                    "items": [
                        "Másold a fájlt a saját mappádba.",
                        "Olvasd el a feladatot kétszer.",
                        "A sárga mezőbe egy betűt írj: A, B vagy C.",
                        "Mentés: 4dk_o10_vezeteknev_keresztnev.docx",
                    ],
                },
                {
                    "kind": "idea",
                    "title": "Egy kérés",
                    "text": "A szomszéd gépét nem nézzük.\nHa elakadtál, jelentkezz.",
                },
            ],
            "takeaways": [
                "A dolgozat a saját mappában készül.",
                "A sárga mezőbe egy betű kell.",
                "Mentés nélkül nincs dolgozat.",
            ],
            "ppt_practice": [
                "Másold a dolgozatot a saját mappádba.",
                "Minden sárga mezőbe egy betűt írj: A, B vagy C.",
                "Mentés: 4dk_o10_vezeteknev_keresztnev.docx",
            ],
            "practice": {
                "intro": "Dolgozat. 20 pont. A sárga mezőbe csak egy betűt írj (A, B vagy C). Nem kell mondat.",
                "selfeval": False,
                "tasks": [
                    {
                        "kind": "choice",
                        "points": 6,
                        "text": "Írd a sárga mezőbe a betűt. Egy betű egy pont.",
                        "choices": [
                            ("A", "digitális eszköz"),
                            ("B", "alkalmazás (applikáció)"),
                            ("C", "adat"),
                        ],
                        "items": [
                            ("okostelefon", "A"),
                            ("Paint", "B"),
                            ("osztálykép a mappában", "C"),
                            ("tablet", "A"),
                            ("böngésző", "B"),
                            ("egy levél szövege", "C"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Hardver vagy szoftver? Írd a betűt.",
                        "choices": [
                            ("A", "hardver"),
                            ("B", "szoftver"),
                        ],
                        "items": [
                            ("egér", "A"),
                            ("Word", "B"),
                            ("monitor", "A"),
                            ("Windows", "B"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 4,
                        "text": "Bemenet vagy kimenet? Írd a betűt.",
                        "choices": [
                            ("A", "bemenet"),
                            ("B", "kimenet"),
                        ],
                        "items": [
                            ("billentyűzet", "A"),
                            ("hangszóró", "B"),
                            ("mikrofon", "A"),
                            ("nyomtató", "B"),
                        ],
                    },
                    {
                        "kind": "mc",
                        "points": 3,
                        "text": "Válaszd ki a helyeset. A sárga mezőbe egy betűt írj.",
                        "questions": [
                            {
                                "q": "Hol dolgozol órán?",
                                "choices": [
                                    ("A", "a tananyag-mappában"),
                                    ("B", "a saját mappádban"),
                                    ("C", "az Asztalon"),
                                ],
                                "answer": "B",
                            },
                            {
                                "q": "Micsoda a .docx fájl?",
                                "choices": [
                                    ("A", "kép"),
                                    ("B", "Word-dokumentum"),
                                    ("C", "zene"),
                                ],
                                "answer": "B",
                            },
                            {
                                "q": "Mit csinál a Mentés másként?",
                                "choices": [
                                    ("A", "mappát és nevet választasz"),
                                    ("B", "csak gyorsan ment (Ctrl+S)"),
                                    ("C", "kinyomtatja a lapot"),
                                ],
                                "answer": "A",
                            },
                        ],
                    },
                    {
                        "kind": "choice",
                        "points": 3,
                        "text": "Igaz vagy hamis? Írd a betűt.",
                        "item_header": "Állítás",
                        "choices": [
                            ("A", "igaz"),
                            ("B", "hamis"),
                        ],
                        "items": [
                            ("A tananyag-mappába mentjük a kész munkát.", "B"),
                            ("Ami digitális, az mindig jobb.", "B"),
                            ("A fájlnévben a neved is szerepel.", "A"),
                        ],
                    },
                ],
            },
            "key": [
                "20 pont. 18–20: 5; 15–17: 4; 13–14: 3; 11–12: 2; 0–10: 1.",
                "Minden sárga mező 1 pont. Csak a betű számít, a kis-nagybetű mindegy.",
                "1: A eszköz, B alkalmazás, C adat.",
                "2: A hardver (egér, monitor), B szoftver (Word, Windows).",
                "3: A bemenet (billentyűzet, mikrofon), B kimenet (hangszóró, nyomtató).",
                "4: B, B, A.",
                "5: B, B, A.",
            ],
        },
        {
            "n": 11,
            "title": "Ismételjünk! Rajz és bemutató",
            "topic": "III. Alkotás digitális eszközökkel",
            "tk": "26–27. oldal",
            "nkp": "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_02_005",
            "goals": [
                "Paintben alakzatokkal rajzolsz.",
                "Egy PowerPoint-dián cím, kép és alakzat van.",
                "Elmented mindkét fájlt a saját mappába.",
            ],
            "tools": "Háló, Paint, PowerPoint, PPT tanári.",
            "timing": [
                ("0–6", "Tankönyv: képzeletbeli robot. Ma: egyszerűbb — ház vagy robot alakzatokból."),
                ("6–22", "Paint: alakzat, kitöltés, felirat. Mentés .png vagy .jpg."),
                ("22–40", "PowerPoint: 1 dia, kép beillesztése."),
                ("40–45", "Mentés, villámnézés."),
            ],
            "notes": "A tankönyv páros robotot kér. 45 percben 1 Paint-kép + 1 dia reális. A 3 diás verzió a 16. vagy a 19. órán jön vissza.",
            "links": [
                ("NKP – rajzeszközök", "https://www.nkp.hu/tankonyv/digitalis-kultura-4/lecke_02_005"),
                ("Wordwall – Paint ablak", "https://wordwall.net/play/32249/303/7130"),
                ("LearningApps – rajzeszközök", "https://learningapps.org/5039187"),
            ],
            "ppt_lead": "Alakzatokból is lehet karakter. A dia nem plakát: kevés szöveg, egy kép.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Ma két program",
                    "left": ("Paint", "Alakzat, kitöltés, felirat. Mentés képfájlként."),
                    "right": ("PowerPoint", "Egy dia: cím + beillesztett kép. Mentés .pptx."),
                },
                {
                    "kind": "steps",
                    "title": "Kép a diára",
                    "steps": [
                        "Paintben kész a rajz, elmented.",
                        "PowerPoint: Beszúrás → Kép.",
                        "A kép ne lógjon le a diáról.",
                        "Cím fent, nagy betűvel.",
                    ],
                },
            ],
            "practice": {
                "intro": "A Word csak a rövid beszámoló. A rajz a Paintben, a dia a PowerPointban készül.",
                "tasks": [
                    {"text": "Hogyan hívtad a Paint-fájlodat? Írd le a nevét.", "rows": 1},
                    {"text": "Mi van a diádon? Cím + egy mondat.", "rows": 2},
                    {"text": "Melyik gombbal illeszted be a képet PowerPointban?", "rows": 1},
                ],
            },
        },
        {
            "n": 12,
            "title": "Alakítsd át! Forgatás, tükrözés",
            "topic": "III. Alkotás digitális eszközökkel",
            "tk": "28–29. oldal",
            "goals": [
                "A mintaképet elforgatod Paintben.",
                "Tükrözöl (vízszintes vagy függőleges).",
                "Új néven mented, a mintát nem írhatod felül.",
            ],
            "tools": "Háló (minta.png), Paint, PPT, NKP feladatok ha marad idő.",
            "timing": [
                ("0–8", "Forgatás vs. tükrözés PPT."),
                ("8–15", "Tanári bemutató Paintben: Kijelölés, Forgatás."),
                ("15–38", "Diák: minta másolása, 2 átalakítás, mentés."),
                ("38–45", "NKP Paint-eszközök, ha kész."),
            ],
            "notes": "A minta a tananyag mappában van. Mentés másként kötelező.",
            "links": [
                ("NKP – másolás művelete", "https://www.nkp.hu/feladat/megjelenites/26356021378"),
                ("NKP – a Paint eszközei", "https://www.nkp.hu/feladat/megjelenites/25276478690"),
            ],
            "ppt_lead": "Ugyanaz a kép: megfordítod vagy tükörbe néz.",
            "slides": [
                {
                    "kind": "two",
                    "title": "Két átalakítás",
                    "left": ("Forgatás", "Elfordítod: 90°, 180°. A ház teteje máshova kerül."),
                    "right": ("Tükrözés", "Tükörkép. Balból jobb lesz. A felirat visszafelé olvasható lehet."),
                },
                {
                    "kind": "steps",
                    "title": "Paintben így",
                    "steps": [
                        "Nyisd meg a másolt mintaképet.",
                        "Kijelölés (szaggatott téglalap) — az egész kép.",
                        "Forgatás: 90° jobbra. Mentés másként: …_forgatva.",
                        "Újra a minta: tükrözés. Mentés: …_tukor.",
                    ],
                },
            ],
            "practice": {
                "tasks": [
                    {"text": "Mi a különbség a forgatás és a tükrözés között? Egy-egy mondat.", "rows": 2},
                    {"text": "Írd le a két új fájlod nevét.", "rows": 2},
                    {"text": "Miért nem szabad a tananyag-mappában felülírni a mintát?", "rows": 1},
                ],
            },
        },
    ]
