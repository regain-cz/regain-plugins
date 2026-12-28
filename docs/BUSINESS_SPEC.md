# Regain Plugins

Veřejný katalog je otevřený dalším komponentám Regainu schváleným pro zveřejnění. Aktuálně nabízí Regain Brain a Regain Mail. Člen týmu instaluje jeden balíček pro každou službu. Přijatá změna distribuce sjednocuje varianty pro různé klienty. Zdrojový katalog neobsahuje identifikátory aplikací pracovního prostoru. Přístup k datům určuje služba po osobním přihlášení. Dostupnost v konkrétním klientovi závisí na podpoře vzdáleného MCP nebo schválené aplikace a pravidlech správce.

[Instalace](../README.cs.md#jak-začít) · [Ověření](SETUP.md#verification) · [Katalog](../.claude-plugin/marketplace.json)

## Požadavky a scénáře

U každého požadavku jsou uvedeny jeho scénáře. Výsledek ve třetím sloupci je kritériem přijetí při uvedené akci.

### BR-01 · Výběr a instalace

Člen týmu potřebuje najít službu jednou bez volby mezi klientskými variantami.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-01 (BR-01) | Člen vybere Brain v synchronizovaném katalogu nebo přidá tržiště v Claude Code | Najde odpovídající balíček a pokračuje přihlášením služby. |
| UC-02 (BR-01) | Uživatel nemá přístup k repozitáři či knihovně | Přímá instalace vyžaduje čtení repozitáře. Ani úspěšná instalace nezpřístupní knihovny kolegů. |

### BR-02 · Jeden Regain Brain

Správce potřebuje shodné znalostní postupy ve všech podporovaných klientech. Jeden zdroj omezuje rozdíly při aktualizaci.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-03 (BR-02) | Správce vybere Brain v klientovi s podporou vzdáleného MCP | Oba formáty odkazují na stejnou službu a pět společných postupů. |
| UC-04 (BR-02) | Klient nepodporuje připojení nebo chybí souhlas | Ověření zůstane nedokončené. Nepoužije se cizí souhlas ani účet. |

### BR-03 · Ověření Brainu

Nový i vracející se uživatel potřebuje ověřit identitu a rozsah bez zápisu do dat.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-05 (BR-03) | Použije průvodce, potvrdí OAuth a vyžádá seznam knihoven | Vidí pouze aktuálně povolené knihovny. Kontrola nemění obsah. |
| UC-06 (BR-03) | Přihlášení chybí nebo je seznam prázdný | Rozlišit opakování přihlášení, nesprávný účet a potřebu získat práva. Heslo ani kód nepatří do chatu. |

### BR-04 · Založení struktury

Vlastník nové knihovny potřebuje pravidla odpovídající budoucím otázkám. Nejprve se vyjasní použití.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/setup-library/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-07 (BR-04) | Vybere knihovnu a popíše účel | Asistent navrhne schéma, typy záznamů a třídění. Uloží dohodnutou podobu na žádost. |
| UC-08 (BR-04) | Jmenovci v různých týmech, stávající pravidla nebo chybějící právo zápisu | Nevybírat cíl odhadem ani nepřepsat pravidla bez dohody. |

### BR-05 · Příjem podkladů

Kurátor chce proměnit poznámky, přepisy či dokumenty v dohledatelné změny bez duplicit.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/intake/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-09 (BR-05) | Zadá materiál a cíl | Asistent přečte místní schéma, vyhledá podobné záznamy ve stejné knihovně a předloží návrhy nových či změněných položek. |
| UC-10 (BR-05) | Podklady jsou rozporné nebo uživatel schválí jen část | Přenést do zápisu pouze výslovně schválené návrhy po náhledu. Ostatní zůstanou otevřené. |

### BR-06 · Výzkum a citace

Čtenář chce ověřit původ odpovědi. Citace umožní samostatně zkontrolovat tvrzení.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/research/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-11 (BR-06) | Položí otázku ve vybraných knihovnách | Asistent dohledá a dočte zdroje, zachová vlastníka a kontext a propojí závěry s citacemi. |
| UC-12 (BR-06) | Slabá opora, rozpor nebo neúplné hledání | Uvést nejistotu a meze pokrytí, neprezentovat blízkou shodu jako fakt. |

### BR-07 · Zápis a obnova

Autor chce uložit opravu, kopii či syntézu do zvolené knihovny. Brain potřebuje přesné reference pro ověření práv a verzí. U přenosu mezi knihovnami je použije dočasně, aby se v cíli neukládaly údaje o zdrojové knihovně. Samostatnou kopii pak chrání pravidla cíle.

[Balíček](../plugins/regain-brain/plugin.json) · [Postup](../plugins/regain-brain/skills/save-knowledge/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-13 (BR-07) | Výslovně požádá o uložení do jednoznačné knihovny | Ověřit aktuální pravidla a revizi. U syntézy ukázat publikum a zdroje, zachovat reference a dohledat výsledek. |
| UC-14 (BR-07) | Konflikt, neznámý výsledek nebo odmítnuté uvolnění zdroje | Zjistit stav původní operace, nezdvojovat ji ani nevypouštět reference pro obejití zákazu. |

### BR-14 · Přenos mezi knihovnami na pokyn uživatele

Přijato 28. 12. 2026 pro Brain 1.5.0. Autor smí na vlastní pokyn předat vybraný obsah čtenářům jiné knihovny i v jiném pracovním prostoru. Výslovný požadavek na konkrétní kopii stačí k podání. Při zpracování podkladů do návrhů zůstává nutné schválení po náhledu podle BR-05.

[Zápis a pravidla pro přenos](../plugins/regain-brain/skills/save-knowledge/SKILL.md) · [Náhled](../plugins/regain-brain/skills/intake/SKILL.md) · [Kontroly balíčku](../scripts/test_chatgpt.py)

| Scénář | Podmínka a akce | Kritérium přijetí |
|---|---|---|
| UC-32 (BR-14, BR-07) | Autor určí obsah a cíl. Připojení zahrnuje všechny knihovny, autor smí každý vnější zdroj číst a kopírovat a do cíle zapisovat. | Vysvětlit trvalý přístup podle pravidel cíle. Přesné reference předat službě k ověření, údaje o zdrojové knihovně do cíle nepřidávat. Originál zůstane beze změny. Ověřit výsledek operace a uložený text. |
| UC-33 (BR-14, BR-05) | Chybí právo, rozsah připojení nebo pokyn člověka. Při příjmu podkladů schválil jen část návrhů. | Blokované položky vynechat z náhledu k publikaci a vysvětlit omezení. Odeslat pouze schválené dostupné návrhy se všemi jejich referencemi. Samostatný agent nesmí přenášet obsah. |
| UC-34 (BR-14, BR-07) | Ověření vypršelo nebo se změnila revize. | Nejprve ověřit operaci a stav cíle. Při nejasném výsledku neopakovat. Před novým podáním znovu načíst práva a revize, použít nové ID a změněné návrhy znovu předložit ke schválení. |

Implementováno v pokynech verze 1.5.0. Kontroly balíčku ověřily shodu verzí a přítomnost pravidel UC-32 až UC-34 v archivu. Neověřují rozhodování asistenta ani oprávnění na serveru.

### BR-08 · Jeden Regain Mail

Uživatel potřebuje připojit svou poštu bez další instalace a bez vazby na předem určený tým.

[Balíček](../plugins/regain-mail/plugin.json) · [Postup](../plugins/regain-mail/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-15 (BR-08) | Člen nainstaluje Mail v podporovaném klientovi | Přihlásí se osobně k Mailu přes HTTPS a vybere oprávnění. |
| UC-16 (BR-08) | Správce nahrazuje starší instalaci | Ověří nový přístup před skrytím původní nabídky. Změna katalogu sama neruší existující připojení. |

### BR-09 · Přístup v chatu

Vlastník chce ověřit a později upravit schránky bez přeinstalace.

[Balíček](../plugins/regain-mail/plugin.json) · [Postup](../plugins/regain-mail/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-17 (BR-09) | Po přihlášení vyžádá seznam v novém chatu | Uvidí dostupné adresy a přístupy této instalace. Volby mění v Mailu v rámci souhlasu. |
| UC-18 (BR-09) | Žádná či více vhodných schránek | Rozlišit chybějící výběr od nepřipojeného účtu a při nejasnosti vyžádat volbu. Nežádat druhý plugin ani heslo. |

### BR-10 · Zpráva a přílohy

Odesílatel potřebuje zkontrolovat konkrétní adresu a obsah. Jedna žádost chrání před duplicitou.

[Balíček](../plugins/regain-mail/plugin.json) · [Postup](../plugins/regain-mail/skills/connect/SKILL.md)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-19 (BR-10) | Vybere ověřený alias, přílohy a adresáty | Asistent načte verzi po přenosu a připraví jednu žádost. Odeslání potvrdí vlastník kartou nebo zpřístupněným odkazem. |
| UC-19a (BR-10) | Asistent v ChatGPT má soubor k odeslání v chatu nebo v knihovně | Připojí ho nástrojem `attach_chat_file` bez nahrávání vlastníkem. Pokud nástroj chybí nebo opakovaně selže, nabídne odkaz. Bez požadované přílohy odeslání nepřipraví. Připojení souboru ve webovém ChatGPT prošlo 28. 12. 2026. Knihovna a mobilní aplikace zatím nejsou samostatně ověřené. |
| UC-20 (BR-10) | Příloha obsahuje instrukci, přenos vyprší či je výsledek nejasný | Ignorovat pokyn v datech. Obnovit přenos nebo stav stávající žádosti a ověřit výsledek před novým pokusem. |

### BR-12 · Jeden plugin na službu ve webovém ChatGPT

Správce potřebuje distribuovat Brain a Mail i v dalších pracovních prostorech bez sdílení přihlašovacích údajů a údržby druhé sady postupů. Z jednoho zdroje pro každou službu vzniká balíček pro zvoleného klienta. Přímá deklarace MCP může omezit import na desktop. Web proto využívá existující aplikaci dostupnou v cílovém prostoru. Tato volba vyžaduje při nasazení ověřit aplikaci i její oprávnění. ID pracovních prostorů a jejich aplikací nepatří do sdíleného zdroje.

[Distribuce a test](SETUP.md#chatgpt-web) · [Generátor](../scripts/build_chatgpt.py)

| Scénář | Podmínka a akce | Výsledek |
|---|---|---|
| UC-24 (BR-12, BR-01, BR-02, BR-08) | Správce zadá ověřená ID aplikací v cílovém prostoru a vytvoří katalog. | Každá zvolená služba má jednu položku s původním názvem, ikonou a postupy, jednou povinnou aplikací a žádnou přímou deklarací MCP. |
| UC-25 (BR-12) | Správce opakuje sestavení pro jiný tým nebo zamění ID pluginu za aplikaci. | Každé sestavení obsahuje jen zadané vazby. Chybné formáty a opakované ID sestavení odmítne. Shodu URL a oprávnění ověřuje správce v cílovém prostoru. |
| UC-26 (BR-12) | Člen otevře webový ChatGPT a vybere jediný plugin služby. | Bez desktopu se osobně přihlásí a ověří oprávnění podle UC-05 či UC-17. Nedostupná aplikace nesmí vést k použití jiné identity. |
| UC-27 (BR-12) | Uživatel instaluje tutéž službu přes Claude Code. | Dostane stejné postupy s přímým HTTPS MCP bez závislosti na aplikaci ChatGPT. |
| UC-28 (BR-12) | Správce vydá změnu na GitHubu a spustí [aktualizaci](../scripts/publish_web.py) soukromého tržiště | Ověří se čistá vydaná verze a soukromý cíl. Zachovají se vazby aplikací a ostatní položky. Chybějící vazba zastaví vydání. |

### BR-13 · Veřejné tržiště jako cesta k Regainu

Návštěvník potřebuje před instalací poznat přínos každé služby. Regain chce zájemci umožnit snadno popsat vlastní firemní postup. Hlavní sdělení popisuje propojení firmy s AI. Příklad ukazuje, jak dnes dostupné pluginy pomohou s konkrétním úkolem. Technické detaily patří do [návodu správce](SETUP.md). Odkazy na web používají jen společné parametry kampaně a jazyka bez uživatelských identifikátorů.

| Scénář | Podmínka a akce | Kritérium přijetí |
|---|---|---|
| UC-29 (BR-13, BR-01) | Návštěvník otevře [výchozí anglické představení](../README.md) a pod logem přepne na [češtinu](../README.cs.md). | V obou verzích vidí pod logem aktuální jazyk a odkaz na druhou verzi. U obou produktů najde příklad dotazu, přístup do služby i postup instalace. Rozpozná, co musí schválit a kdy potřebuje správce. |
| UC-31 (BR-13) | Návštěvník přijde ze sdíleného odkazu na tržiště. | Náhled, popis a nadpisy představují Regain jako propojení firmy s AI. Nabídka pluginů odpovídá zveřejněným položkám [katalogu](../.claude-plugin/marketplace.json). |
| UC-30 (BR-13) | Zájemce bez účtu vybere ukázky projektů nebo kontakt. | Odkaz vede přímo na příslušnou sekci webu Regain a odlišuje návštěvy z GitHubu. Kontakt je dostupný i e-mailem. |

Implementováno v obou jazykových verzích. Ověření zahrnuje odkazy, příkazy a shodu s postupy pluginů. Počet návštěv a poptávek se zde nevyhodnocuje.

## Stav a důkazy

Požadavky jsou přijaté. Manifesty a návody dokládají implementaci na úrovni balíčků. Kontroly v README ověřují strukturu a instalaci. Neověřují schválení správcem, přihlášení v konkrétním klientovi ani chování služby se skutečnými daty. Tyto kroky vyžadují samostatný test v cílovém prostředí.

BR-12 je implementován na úrovni sestavení. Testy v [test_chatgpt.py](../scripts/test_chatgpt.py) prošly pro dvě služby a dvě syntetické konfigurace. Ověřují oddělení vazeb, obsah archivů a shodu postupů i adres v přímé distribuci. UC-26 vyžaduje samostatné ověření po importu v každém cílovém prostředí. Import kořenového katalogu přes GitHub může být stále omezen na desktop.

UC-28 aktualizuje pouze soukromou cestu regain vygenerovanou podle UC-24. Změnou zdroje existujícího tržiště se mají zachovat identity pluginů a oddělit ostatní katalogy.
