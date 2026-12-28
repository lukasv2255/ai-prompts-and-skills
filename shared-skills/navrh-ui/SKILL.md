---
name: navrh-ui
description: >
  Návrh vzhledu obrazovky nebo její části jako klikací stránka na localhostu: nahoře přepínač
  variant (A, B, C…) a scénářů (stavy, chyby, prázdno, dlouhé texty), pod ním celá obrazovka
  ve skutečném vzhledu aplikace. Každá varianta je vidět v každém scénáři. Do chatu dá
  porovnání variant a doporučení. Aplikaci samotnou nemění, dokud uživatel variantu nevybere.

  Použij VŽDY, když uživatel řekne:
  - "udělej návrh UI" / "navrhni UI" / "navrhni vzhled" / "udělej návrh obrazovky"
  - "navrhni, jak by to mohlo vypadat" / "ukaž mi, jak to bude vypadat"
  - "několik návrhů" / "dej mi varianty" / "navrhni přesun / jiné rozložení" (u obrazovky)
  - "znovu návrh" (další kolo u rozpracovaného návrhu)
  - "/navrh-ui <co>"

  Nepoužívej, když uživatel dá jasný pokyn k jedné konkrétní úpravě ("odstraň odkaz",
  "přejmenuj tlačítko"): tu rovnou proveď.
---

# navrh-ui — návrh vzhledu ve všech scénářích

Uživatel si návrh prokliká a vybere písmenem („B“). Varianta, která vypadá dobře na jednom
hezkém příkladu, se často rozbije na chybě nebo dlouhém jméně, proto se ukazuje na všech scénářích.

## Postup

1. **Najdi obrazovku v kódu.** Zjisti, z čeho se skládá a na čem závisí její vzhled:
   projdi podmínky ve vykreslování (stav, role, prázdná data, chyba). Co se z návrhu ztratí
   nebo je jinde dvakrát, napiš do chatu.
2. **Sepiš scénáře** podle seznamu níž. Vezmi všechny, které v kódu opravdu nastávají a mění
   vzhled navrhované části.
3. **Připrav 3–4 varianty**, které se liší rozložením, ne odstínem. Když uživatel popsal jednu
   konkrétní podobu, stačí ta a „Dnes“ k porovnání.
4. **Obrazovky vyrob ze skutečné aplikace**, ne od oka: její styly a její HTML nad vymyšlenými
   daty (viz Odkud vzít HTML). Navrhovanou část vyměň, zbytek stránky nech, ať je vidět celek.
5. **Sestav stránku** skriptem a pošli odkaz (viz Sestavení).
6. **Do chatu** dej tabulku variant (jak vypadá, plus, mínus), jedno doporučení s důvodem,
   vypsané scénáře a na konec otázku, kterou variantu zapracovat.
7. **Po výběru** variantu zapracuj do aplikace, pusť dotčené testy a pošli odkaz na aplikaci.

Další kolo („tohle pryč, pak znovu návrh“) přepíše tentýž návrh ve stejné složce, adresa zůstane.

## Scénáře

Projdi celý seznam a vyřaď jen to, co na obrazovce nastat nemůže:

| Okruh | Příklady |
|---|---|
| Stavy věci | každý stav, který mění vzhled: běží, čeká na člověka, hotovo, zrušeno |
| Data | běžná, žádná, jeden kus, hodně kusů, chybějící údaj |
| Délka | dlouhé jméno, dlouhý název stavu, velká částka |
| Problém | chyba, varování, akce, která teď nejde, i s důvodem |
| Otevřené prvky | rozbalený řádek, otevřený formulář, potvrzení |
| Práva | jen čtení, bez přístupu k části údajů |
| Šířka | telefon: přepínač je ve stránce vždy, scénář se na něj nezakládá |

- Nezávislé věci dej do **samostatných os** (stav × práva). Každá osa násobí počet obrazovek,
  proto víc než dvě osy vedle variant jen výjimečně. Dlouhé jméno a podobně přidej jako
  další hodnotu stávající osy.
- Kombinaci, která nastat nemůže, zapiš do `nejde` s důvodem. Skript nepustí návrh, ve kterém
  kombinace chybí bez vysvětlení.

## Odkud vzít HTML

V tomhle pořadí:

1. Projekt má vlastní snímkovač obrazovky (hledej `snimek_ui`) → použij ho a doplň scénáře.
2. Vykreslovací funkce jde zavolat mimo prohlížeč (šablona na serveru, funkce vracející HTML,
   testy s Node) → zavolej ji nad testovacími daty. Scénář nastav změnou stavu v datech.
3. Jinak napiš HTML ručně se styly a třídami aplikace. V chatu řekni, že jde o ruční maketu.

Nová obrazovka bez předlohy: vezmi styly projektu, a když žádné nejsou, zvol jednoduchý základ.

## Sestavení

Založ `<složka návrhů projektu>/<název>/` (vzor hledej v projektu, typicky `docs/**/navrhy/`;
když nic není, `docs/navrhy/`) a v ní `navrh.json`:

```json
{
  "nazev": "Hlavička spisu",
  "popis": "Údaje jsou vymyšlené.",
  "styl": ["../../app/styl.css"],
  "styl_navic": ".nova{display:flex}",
  "osy": [
    {"k": "varianta", "n": "Varianta", "hodnoty": [
      {"k": "A", "n": "číslo nad jménem", "popis": "Jedno patro, jméno je menší."},
      {"k": "B", "n": "číslo a jméno zvlášť", "popis": "Nejpravidelnější."}]},
    {"k": "scenar", "n": "Scénář", "hodnoty": [
      {"k": "rada", "n": "Spis v řadě"}, {"k": "chyba", "n": "Chybí telefon"}]}
  ],
  "obrazovky": {"A.rada": "<main>…</main>", "A.chyba": {"soubor": "casti/A.chyba.html"}},
  "nejde": {"B.chyba": "důvod, proč nastat nemůže"}
}
```

- První osa jsou varianty. Klíč obrazovky = klíče hodnot v pořadí os, spojené tečkou.
- `styl`: soubory CSS, nebo HTML, ze kterého se vezmou bloky `<style>`. Cesty jsou od `navrh.json`.
- Při větším počtu obrazovek `navrh.json` generuj skriptem, nepiš ho ručně.

```bash
python3 ~/ai-prompts-and-skills/shared-skills/navrh-ui/scripts/sestav.py <složka>
~/ai-prompts-and-skills/shared-skills/_shared/serve.sh <složka> index.html
```

Stránka umí přepínat osy, **Všechny scénáře pod sebou**, šířku telefonu a drží výběr v adrese
(`#B.chyba`), takže jde poslat odkaz přímo na jeden scénář.

## Pravidla

- **Jen vymyšlená data.** Žádná skutečná jména, kontakty, účty ani částky z ostrých systémů.
- **Jen localhost.** Na web návrh nedávej. Platí i omezení projektu (NDA).
- **Aplikaci při návrhu neměň.** Výjimka je to, co uživatel ve stejné zprávě výslovně nařídil.
- **Vzhled sám nekontroluj** v prohlížeči, pokud o to uživatel nepožádá, a řekni, že jsi ho neviděl.
- Odkazy v návrhu nikam nevedou, tlačítka uvnitř obrazovky nic nedělají. Otevřený formulář
  je proto samostatný scénář.
