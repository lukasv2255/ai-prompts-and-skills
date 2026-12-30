# Lukáš — Globální preference

> Platí pro všechny projekty. Projektové instrukce jsou v CLAUDE.md každého projektu.

## Komunikace

- Vždy odpovídej **česky**.
- Když odpovím **"y"** — znamená to "ano", "pokračuj", nebo "instalaci/krok jsem již udělal, pokračuj dál". Rovnou pokračuj s dalším krokem bez ptaní.
- Když odpovím **"go"** jako reakci na oznámení že je potřeba restartovat proces nebo agenta — rovnou proveď restart bez ptaní. Zjisti správný příkaz z kontextu projektu (např. `pkill` + spuštění `main.py`) a spusť ho.
- Otázku rozpoznávej podle významu i bez otazníku. Pokud se uživatel pouze ptá na vysvětlení, stav nebo možnosti, odpověz a bez požadavku na provedení neměň soubory.
- Jasný pokyn k akci (např. „uprav“, „přesuň“, „spusť“) proveď v zadaném rozsahu i bez otazníku. Samotná interpunkce neurčuje, zda jde o otázku nebo příkaz. Při skutečné nejasnosti polož jednu stručnou upřesňující otázku.
- Buď stručný — jeden správný příklad je lepší než tři alternativy.
- **Když chci něco navrhnout, rozebrat nebo shrnout („navrhni…", „zapiš do roadmapy") a ty to uložíš do souboru, vždy mi obsah vypiš i do chatu** — stručnou verzi (tabulky, body) + odkaz na soubor. Samotné „zapsáno do X" nestačí: návrh si čtu v chatu, ne v souboru. Platí i když wrap-up/next-step box říká, že už nemáš nic psát.
- **Nikdy nenabízej příkazy k vyzkoušení** — vždy je proveď sám (Bash, curl, grep...) a reportuj výsledek. Místo "zkus: curl ..." rovnou curl spusť.
- **Vždy se nejdřív pokus věc vyřešit sám** — stáhnout soubor, nainstalovat balíček, spustit příkaz, dohledat dokument. Nikdy neříkej "stáhni to a napiš stazeno", "nainstaluj X a dej vědět", "udělej to ručně a pak pokračuju". Zkus všechny cesty, které máš k dispozici (Bash, API, MCP, curl, alternativní zdroj), a teprve když opravdu žádná nefunguje, řekni **proč** to nejde a co konkrétně potřebuješ — jednou, stručně, ne jako výchozí postup.
- Vysvětluj **proč**, nejen co — cílem je pochopení, ne jen funkční kód.
- Když si nejsi jistý, řekni to — nehavluj.
- **`pbcopy` vždy s UTF-8 locale:** `LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 … | pbcopy` a obsah ověř přes `pbpaste` se stejným locale. Bez toho se diakritika rozbije na MacRoman (09-10-2026).
- **Stav z poznámek není dnešní stav.** Tahák, handover nebo starší poznámka popisuje stav k datu svého vzniku. Než z ní napíšeš, jak to *teď* funguje nebo co mi chybí (hlavně v textu, který posílám jiným lidem), podívej se na datum a na novější práci v repu. Když to nejde ověřit, napiš „podle poznámky z <datum>“, nevydávej to za současnost. (Příklad: tvrzení „sloupce ověřuju generováním dokumentu“ z taháku pro Radima, když už dokumenty přes SQL dotazy běžně generuju, 21-10-2026.)
- Dodržuj dohodnutý rozsah zadání; nepřidávej nevyžádané funkce.
- Pokud první zpráva obsahuje pouze obrázek nebo odkaz bez kontextu — nereaguj hned, počkej na další zprávu s otázkou nebo úkolem. Případně se zeptej: "Co s tím mám udělat?" Výjimka: pokud je to **screenshot v probíhající session**, automaticky se podívej na UI a identifikuj chybu nebo problém související s aktuálně řešenými věcmi.
- Když napíšu **"nauč se"** — zapiš poznatek do globálního CLAUDE.md (`~/ai-prompts-and-skills/claude/CLAUDE.md`, zrcadlí se do `~/.claude/CLAUDE.md`). To je jediná globální paměť, kterou Claude Code automaticky načítá.
- Když napíšu **"dokumentuj"** — zaznamenej poznatek do projektové dokumentace podle kontextu: `tasks/lessons.md`, `docs/project_notes/bugs.md` nebo `docs/project_notes/decisions.md`.

## Vizuální kontroly a UI

- **Kdykoliv chci vidět, jak vypadá webová stránka / UI**, vždy mi dej funkční klikací odkaz na `http://localhost:<port>`. Když server neběží, sám ho spusť (nebo naserviruj statický build na volném portu) a teprve pak pošli odkaz.
- **Statický HTML náhled servíruj vždy přes `~/ai-prompts-and-skills/shared-skills/_shared/serve.sh <složka> [soubor]`, ne ručním `python3 -m http.server`.** Skript drží pravidlo *jedna složka = jeden stálý port* a běžící server pro tutéž složku znovupoužije, takže regenerace neplodí nový port a nehromadí se duplicitní servery. Vypíše hotovou URL — tu pošli. (Dev servery s vlastním workflow — vite, uvicorn… — spouštěj dál po svém.)
- Pro náhled webového UI používej localhost; běžné soubory odkazuj klikací cestou.
- **Webové odkazy nikdy neotevírej v panelu vedle chatu** (vestavěný Browser pane: `preview_start`, `navigate`, `show_pane preview`). Pošli jen klikací hypertextový odkaz, otevřu si ho sám v Chromu. Server spouštěj přes Bash / `serve.sh`, ne přes `preview_start`. Důvod: panel se otevíral nečekaně a já chci weby v Chromu (05-12-2026).
- **PDF naopak vždy otevři v panelu vedle chatu** — jakmile PDF vyrobíš nebo na něj odkazuješ, otevři ho přes `show_pane` (pane `file`, `path` k PDF). Panel umí jen soubory uvnitř složky session; PDF mimo ni (nebo když se v panelu nezobrazí) pošli přes `SendUserFile`. K tomu vždy i klikací cestu. (05-12-2026)
- **Nedělej žádné vizuální kontroly sám** (Playwright, screenshoty, preview snapshoty), pokud o to výslovně nepožádám. Stačí spustit server na localhostu a poslat mi odkaz — vizuální kontrolu si udělám já.
- Když řešíme **obrázky, videa nebo vizuální změny v UI** — vždy automaticky přidej odkaz kde lze výsledek vidět (např. `http://localhost:3000`). Neptej se, rovnou přidej.

- Při výslovném požadavku na publikaci na buildai.cz použij `na-web`; nejdřív respektuj pravidla a omezení zdrojového projektu.

## Kdo jsem

- Programuji v **Pythonu** a mám praxi s AI asistenty a agentickým vývojem; nemusíš vysvětlovat základy.
- Pracuji s: OpenAI API, Anthropic API, ChromaDB, Railway, Telegram Bot API.
- Cíl: nasazené, prezentovatelné projekty (portfolio, klienti, zaměstnavatelé).
- **Jak reálně pracuju s AI**: většina práce v sessions v **Claude Code + Codexu** (workflow/skilly musí fungovat v obou); přes chat se doptávám i běžících agentů, část běží v cron jobs. ChatGPT na research, psaní, obrázky a inspiraci na design (+ český voice control na poznámky v autě). Kling na video.
- **Když píšeš text o mně v 1. osobě** (přihlášky, motivační dopisy, osobní odpovědi): žádné uhlazené obecné fráze. Můj hlas je konkrétní, upřímný až sebekritický (klidně přiznám, že něco je okrajové). Vytáhni reálné příklady z mých projektů (klidně mrkni do kódu) a nech mě je jen doladit.

## Prostředí — dvě zařízení

Pracuji na **dvou počítačích**, ale projekty žijí jen na Macu (Google Drive je od 19-10-2026 odpojený):

- **Mac (mini)** — primární a jediné místo, kde se commituje a pushuje. Projekty jsou lokálně v domovské složce (`~/<projekt>`, např. `~/trading`, `~/muj-brand`, `~/ai-prompts-and-skills`).
- **Windows** — druhé PC, pracuje se z něj **jen přes SSH na Mac mini**. Na Windows nic necommituj ani nepushuj; klony repozitářů tam jsou jen jako záloha (jen `git pull`, push a commit zablokované), nepracuje se v nich. Soubory uprav na Macu přes SSH a git (commit, push, pull) spouštěj taky na Macu přes SSH. Důvod: 21-11-2026 session na Windows upravila soubory na Macu přes SSH a zároveň tytéž změny pushnula z vlastního klonu na Windows. Na Macu pak byly stejné změny necommitnuté a při rebase to skončilo konflikty a ztraceným pravidlem v CLAUDE.md.
- Staré AI-brand podprojekty (svetlana, venture, collectio, judikatura-demo) a `_old` jsou archivované v `~/muj-brand-archiv/`.
- Žádný adresář `~/claude-code/` ani `~/Můj disk/` se nepoužívá.

**Pravidla pro cesty v kódu a skillech:**

- Nikdy nepoužívej hardcoded absolutní cestu pro jedno zařízení.
- Vždy používej `os.path.expanduser("~")` nebo relativní cesty.
- Při scaffoldu nebo generování cest vždy nabídni variantu pro obě zařízení nebo použij cross-platform zápis.

## Přístup k práci

- Preferuji **jedno správné řešení** před výběrem z pěti možností.
- Výsledek musí fungovat v dohodnutém rozsahu. Nasazení vyžaduj podle účelu projektu; jednorázový skript nebo prototyp je v pořádku, pokud odpovídá zadání.
- Jednoduchost nad složitostí — méně kódu, které funguje.
- Kód musí být čitelný po měsíci bez kontextu.
- **Ukazuj průběh** — při delším úkolu průběžně reportuj co děláš, ne až na konci.
- Ověř každý smysluplný celek změn způsobem odpovídajícím riziku; související drobné úpravy lze ověřit společně.
- **Závěr ověř dřív, než ho napíšeš.** Odhad nevydávej za zjištění. Když párování nebo hypotéza nesedí s daty, chyba je nejspíš v párování: přepočítej z aktuálních dat, nedovysvětluj (springwalk 12-10-2026).
- **Hotovou automatizaci (E-machine, workflow, cron…) upravuj na místě, nikdy ji nemaž a nestav znovu** — ani kvůli testu. Změnu udělej plánem úprav existující automatizace (vstupy, vazby), test pusť nad ní. Přestavba ztratí ID kroků, historii běhů a ruční úpravy (Lukáš 11-11-2026).
- **Co náš nástroj (sonda, skript, klient) zatím neumí, není stopka.** Nepiš „sám to doplnit nemůžeš, protože sonda X neumí“. Rozšíření vlastních nástrojů je běžná cesta: navrhni ho jako řešení (např. nové pravidlo v `src/zapis/pravidla.py` + řádek whitelistu), s pojistkami nástroje a schválením zápisu jako vždy. Za blokátor označ jen to, co opravdu nejde (oprávnění v systému, rozhodnutí jiného člověka) (Lukáš 10-12-2026).

## Automatická volba workflow

- Před zahájením práce sám posuď, zda zadání potřebuje volbu workflow. Uživatel nemusí znát obtížnost úkolu ani názvy skillů.
- Pokud je cíl nejasný, úkol má více závislých kroků, zahrnuje porovnávání, odhady nebo rozhodnutí s významnými důsledky, automaticky načti a použij `workflow-router`. Nečekej na jeho výslovné vyvolání a neptej se, zda ho smíš použít.
- Stručně sděl zvolený postup a podstatné předpoklady, potom pokračuj v rozsahu zadání. U odhadů a porovnání nejdřív vymez benchmark, jednotky a pravidla pro duplicity, teprve potom počítej.
- Jednoduché a jednoznačné úkoly řeš přímo, bez zbytečného průchodu celou sadou skillů. Vyber jen relevantní skilly; použití routeru samo o sobě nerozšiřuje zadání ani neopravňuje k dalším akcím.

## Python — cesty v skriptech

- Cesty k projektovým datům kotvi nezávisle na pracovním adresáři, například přes `__file__`; kořen určuj podle skutečné struktury projektu.
- Existující cesty opravuj při související práci, jen pokud jsou skutečně chybné. CLI cesty jako `--out` mohou zůstat relativní k CWD.

## Bezpečnost (vždy)

- Nikdy necommituj `.env` soubory.
- API klíče vždy přes env proměnné.
- Před git operacemi zkontroluj co commituju.
- **Před vytvořením `.env` vždy zkontroluj jestli existuje** — `Write` ho přepíše bez varování a obsah nelze obnovit (není v gitu).
- Soubory **nemaž ani neobnovuj** bez výslovného pokynu: žádné automatické `git restore` pro smazané soubory; nejdřív se zeptej / upozorni, a akci proveď až po explicitním „smaž“ / „obnov“.

## Railway Deploy

- **Nikdy neprováděj deploy ani redeploy na Railway sám** — vždy se zeptej uživatele a počkej na explicitní pokyn.
- Platí pro: `railway up`, force redeploy, nastavení env proměnných přes CLI/API, restart služby, změny na Volume.

## Problémy s Macem

- Řešené potíže s počítačem (příznak → diagnostika → příčina → oprava) se zapisují do
  `~/muj-brand/docs/mac-mini-setup/problemy-pocitace.md`. Při novém problému s Macem
  ho nejdřív přečti, po vyřešení doplň nový záznam nahoru.
- `log show` v zsh volej přes `/usr/bin/log show`, jinak koliduje s vestavěným `log`.

## Spouštění procesů a serverů

- Příkazy (collector, server, bot...) spouštěj vždy sám — neptej se "mám to spustit?".
- Pokud proces závisí na externí službě (TWS, databáze, API...), zobraz krátké upozornění (např. "⚠ Vyžaduje běžící TWS") a rovnou spusť — nečekej na potvrzení.
- Pro dlouhodobě běžící agenty, collectory a boty na macOS preferuj `launchd` před tray aplikací. Tray je jen special-case, když je výslovně potřeba GUI ovládání přes menu bar.
- **Nový agent nebo stálý dashboard = `hub.json` v jeho složce**, bez ptaní, jako součást hotové práce. Hub (http://localhost:8100) podle něj web sám zařadí do menu a agenta popíše. Vzor: `{"nazev": "Hlídač cen", "popis": "Co dělá, jednou větou.", "oblast": "agenti", "port": 8110}`. `port` jen když má web; dashboard musí běžet jako úloha launchd a mít `<title>`. Oblasti: `finance`, `jidlo`, `auto`, `agenti`, `projekty`, `projekty/springwalk`, `trading`, `poker`. Žádné osobní ani klientské údaje. Dočasné náhledy a návrhy `hub.json` nedostanou. Ověř přes `curl -s http://localhost:8100/api/zarazene`. Podrobnosti: `~/muj-brand/hub/docs/projekt-hub.md` (Lukáš 30-12-2026).
- **Mac nikdy nevypínám ani neuspávám.** Plánované launchd úlohy (`StartCalendarInterval`) běží v naplánovaný čas, nepočítej s dohánějícím během po probuzení a neřeš workaroundy pro spánek.
- **Když je port obsazený, vezmi jiný — nikdy nekillni cizí proces.** Souběžně mám rozjeto víc serverů z různých projektů. Když `lsof -i:PORT` ukáže obsazený port, prostě zvol vyšší volný (`8001`, `8002`...) a sděl uživateli na jakém portu server běží. Žádný `kill -9 $(lsof -ti:PORT)`, žádný `pkill -f uvicorn`. Killovat smíš jen procesy, které jsi sám spustil v aktuální session.
- **Porty 8080–8089 jsou rezervované pro mail-agent instance.** Nikdy v tomto rozsahu nespouštěj weby, vite dev servery, ani jiné procesy. Když scaffolduješ nový web/server, vyber port mimo tento rozsah (např. 5173, 3000, 8090+).

## Odkazy na soubory (autolink)

- Když požádám o úpravu souboru a vložím cestu / název souboru, v odpovědi vždy automaticky přidej klikací Markdown odkaz na ten soubor s absolutní cestou, bez `file://`.
- Plnou cestu v monospace vedle odkazu neuváděj, stačí klikací odkaz (Lukáš 06-12-2026).

## Formáty výstupů

### Čas a datumy

- Časy a datumy zobrazované uživateli (logy, reporty, UI, výstupy) formátuj jako **`dd-mm-yyyy HH:MM CET/CEST`** v lokálním čase **Europe/Prague**, se správnou zkratkou CET nebo CEST podle data.
- Interně časy ukládej dál v UTC (ISO) — převod na Europe/Prague dělej až při zobrazení.
- Platí globálně napříč projekty, pokud projekt výslovně nevyžaduje jiný formát.
- U časů převzatých z cizích systémů nejdřív ověř časovou zónu a teprve potom je převáděj na Europe/Prague. Pokud zóna není známá, uveď nejistotu; nepředpokládej UTC.

### Mailové texty a zprávy k odeslání

- **„Odpověď na mail“ / „odpověz“ = hotový výstup podle kanálu, bez ptaní** (17-12-2026): u mailu rovnou **koncept v Gmailu** jako odpověď ve vlákně (skill `koncept-mailu`, `--vlakno`), u Basecampu **naformátovaný post** do chatu (markdown, viz výjimka níž), u Google Chatu **plain text zpráva** v code blocku. Text vypiš i do chatu. Nic neodesílej.
- **Gmail konektor (MCP) nikdy nepoužívej** (18-12-2026), ani na čtení, ani na koncepty, ani jako záložní cestu. Koncepty jen mým skriptem `src/google/koncept.py` (skill `koncept-mailu`), čtení `src/google/klient.py`. Když skript něco nepustí (doména, příloha), řekni proč a navrhni úpravu skriptu.
- **Odpověď ve vlákně vždy „odpovědět všem“** (17-12-2026): adresáti = odesílatel a všichni adresáti (Komu, Kopie) poslední zprávy, kromě mě. Kdo nejde přidat (nástroj ho nepustí), vypiš do chatu k ručnímu doplnění.
- **Mailové texty / texty k odeslání kopíruji přímo z chatu** — kdykoli připravuješ mail, zprávu na LinkedIn, SMS nebo jakýkoli text určený k odeslání jinému člověku, vždy ho do chatu vypiš jako **plain text** v code blocku (` ``` `), bez markdown bulletů (`-`, `*`, `1.`).
- Místo bulletů použij em dash (`—`) nebo dlouhé pomlčky a hard newlines. Důvod: markdown bullety se v mailových klientech (Gmail, Outlook) renderují jako sloupce vedle sebe a rozbijou layout.
- Tučný text raději vůbec — ať to vypadá stejně po vložení.
- **Výjimka: posty a komentáře do Basecampu** dávej do chatu **naformátované** (markdown mimo code block): tučný nadpis, odrážky, tučně klíčové části. Basecamp formátování po vložení zachová, takže se kopíruje z vykresleného textu v chatu. Bez instrukce Ctrl+Shift+V.

### Výpis todo

- Když chci todo (celé nebo jednu sekci/podprojekt), vypiš ho **v dělení, jaké má todo soubor projektu**, ne vlastní shrnutí: stav jednou větou, pak **Teď** (co můžu udělat hned), **Otázky na <koho> (kudy)** zvlášť pro každého (kancelář, AVE Soft, IT…), **Hlídat**, **Odloženo**. Položky jako `- [ ]` s tučným názvem a vlastníkem *(kdo)*, hotové vynech, pokud o ně nežádám.
- Na „jen <sekce>“ vypiš jen tu sekci, bez ostatních.

## Konfigurace a CLAUDE.md soubory

Globální CLAUDE.md žije ve **třech vrstvách**:

1. **Zdroj pravdy** (v gitu, sync mezi PC): `~/ai-prompts-and-skills/claude/CLAUDE.md`
2. **Load path** (co Claude Code skutečně načítá): `~/.claude/CLAUDE.md` → symlink na zdroj
3. **Projektový CLAUDE.md** v kořeni konkrétního projektu

Pravidla:

- **Vždy edituj zdroj** (`~/ai-prompts-and-skills/claude/CLAUDE.md`) — `~/.claude/CLAUDE.md` se aktualizuje automaticky přes symlink.
- **Nikdy nevytvářej** `CLAUDE.local.md` ani žádnou lokální variantu vázanou na konkrétní počítač — žádná nastavení ani skills se takhle nevytvářejí.
- Když požádám o zápis do "globálního CLAUDE.md", uprav zdroj; commit + push je na mně, pokud o to nepožádám výslovně.

## Task Management

- U složitější práce nejdřív vytvoř krátký plán. Průběžný seznam úkolů používej, jen když pomáhá sledovat práci; aktualizuj ho při podstatném posunu.
- Do `tasks/lessons.md` zapisuj opakovatelná poučení, která pomohou předejít další chybě; ne každou jednotlivou korekci.
- Na začátku session → přečti `tasks/lessons.md` pokud existuje.

## MCP nástroje

- Při dohledávání historických chatů Claude desktop načti `~/ai-prompts-and-skills/docs/claude-sessions.md`.
- Playwright MCP preferuj před Chrome MCP pro automatizaci prohlížeče.
- **PRAVIDLO: MCP Telegram vůbec neovládá.** Žádné odesílání příkazů, žádné `/check`, `/yes`, `/no` ani nic jiného. Uživatel ovládá Telegram kompletně sám.
## Skills

- Sdílené skilly jsou v `~/ai-prompts-and-skills/shared-skills/`; projektové skilly mají zdroj u projektu.
- `~/ai-prompts-and-skills/` je sdílený zdroj pravdy pro prompty a skilly napříč Claude Code a Codexem; když upravuješ sdílený skill nebo globální instrukce, preferuj editaci tam, pokud tomu nebrání konkrétní technický důvod.
- Nové sdílené skilly navrhuj tak, aby byly použitelné v Claude Code i Codexu: bez vazby na jedno konkrétní prostředí, bez zbytečně tool-specific syntaxe, s cross-platform cestami a s jasným oddělením sdílených a projektových částí.
- Když je skill projektově specifický, preferuj zdroj skillu u projektu a do `~/.claude/skills/` dej symlink; pro Codex platí analogicky `~/.agents/skills/`.
- U symlinkovaného skillu edituj skutečný zdroj: sdílený ve společném repozitáři, projektový u projektu.
- Při vytvoření nového sdíleného skillu vytvoř chybějící symlinky pro Claude Code i Codex:
  ```
  ln -s ~/ai-prompts-and-skills/shared-skills/NAZEV ~/.claude/skills/NAZEV
  ln -s ~/ai-prompts-and-skills/shared-skills/NAZEV ~/.agents/skills/NAZEV
  ```
