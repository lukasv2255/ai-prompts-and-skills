---
name: html-na-pdf
description: >
  Vyrobí PDF z libovolné HTML stránky (report, výkaz, nabídka, tahák, prezentace)
  přes headless Chrome: stránku naservíruje na localhostu, vytiskne ji do PDF
  a vypíše počet stran. Obecný nástroj pro všechny projekty; jednorázové PDF skripty
  v projektech se nepíšou. Vzhled PDF řídí tiskové styly stránky (`@media print`, `@page`).
  Použij kdykoliv uživatel říká:
  - "udělej z toho PDF" / "vyexportuj report do PDF"
  - "potřebuju PDF verzi nabídky / výkazu / taháku"
  - "kolik stran má to PDF" / "zhusti to na 2 strany"
  - "pošli to PDF do mobilu" / "dej mi to na telefon přes iMessage"
  - "/html-na-pdf <soubor.html> [výstup.pdf]"
---

# html-na-pdf — PDF z HTML stránky

Jedno místo, kudy vzniká PDF z HTML. Volají ho i jiné skilly (`report-mesicni`).

## Postup

1. **Naservíruj složku se stránkou** (ne `file://` — jinak chybí fonty a obrázky):
   ```bash
   ~/ai-prompts-and-skills/shared-skills/_shared/serve.sh <složka> <soubor.html>
   ```
   Skript vypíše URL (jedna složka = jeden stálý port).
2. **Vytiskni do PDF:**
   ```bash
   python3 ~/ai-prompts-and-skills/shared-skills/html-na-pdf/pdf.py <url z kroku 1> <výstup.pdf>
   ```
   Výchozí výstup je vedle HTML se stejným jménem (`report.html` → `report.pdf`).
   Skript vypíše počet stran (s `pypdf`, jinak jen velikost).
3. **Stránkování a vzhled** se ladí v HTML, ne ve skriptu:
   - `@page { size: A4; margin: … }` (na šířku: `size: A4 landscape`),
   - `@media print { … }` — skrýt navigaci, zhustit písmo a mezery, `break-inside: avoid`
     u karet a tabulek, `print-color-adjust: exact` pro barevná pozadí.
   Když má PDF vyjít na daný počet stran a nevychází, zhusti tiskové styly, obsah nezkracuj.
4. Pošli cestu k PDF a počet stran.
5. **Do mobilu** (když uživatel řekne „pošli do mobilu“, „na telefon“, „iMessage“):
   ```bash
   python3 ~/ai-prompts-and-skills/shared-skills/html-na-pdf/do_mobilu.py <výstup.pdf> ["text zprávy"]
   ```
   Pošle PDF přes iMessage na Lukášův mobil (jen text, např. odkaz: `do_mobilu.py --text "…"`); funguje pak i offline mimo domácí síť.
   Příjemce je v `IMESSAGE_TO` nebo `~/.config/do-mobilu/prijemce` (mimo git).
   Jen macOS. Posílá se jen na vlastní číslo, nikdy jinému příjemci.

## Pravidla

- PDF je výstup — ukládá se k dokumentu (do `docs/…` projektu), skript zůstává tady.
- Do projektu se nepíše vlastní PDF generátor (WeasyPrint, kopie `pdf.py`…); co skript
  neumí, se doplní sem pro všechny.
- Když stránku pro PDF píšeš sám (jednostránkový report), nedávej pod nadpis podtitul se zdrojem
  a obdobím ani patičku o metodice („Posouzeno z…“, „Podrobnosti: <soubor>“). Jen nadpis a obsah
  (Lukáš 10-12-2026).
- Vyžaduje nainstalovaný Google Chrome (Mac i Windows; na Linuxu `google-chrome`/`chromium`).
