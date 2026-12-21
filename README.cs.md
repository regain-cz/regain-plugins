<a href="https://regain.cz/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=regain_plugins&amp;utm_content=cs_logo#uvod">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/regain-dark.svg">
    <img alt="Regain" src="assets/regain-color.svg" width="172">
  </picture>
</a>

[English](README.md) · **Česky**

# Vaše firma propojená s AI.

Pluginy Regain propojují nástroje, které váš tým denně používá, s Claude Code a ChatGPT. Vyberete si pluginy, přihlásíte se vlastním účtem a určíte, k čemu bude mít asistent přístup.

[Jak začít](#jak-začít) · [Co stavíme v Regainu](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=cs_projects#projekty) · [Probrat vlastní řešení](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=cs_intro#kontakt)

## Jak tým vyřídí změnu zakázky na poslední chvíli

**„Stihnete dodat zakázku do pátku, když dnes změníme rozměry?“**

Než zákazníkovi slíbíte termín, potřebujete vědět, co jste si domluvili a co ještě musí potvrdit výroba. **Regain Brain** dohledá podklady a ukáže zdroje. **Regain Mail** najde související e-maily a připraví odpověď, kterou před odesláním schválíte.

## Regain Brain

**Dohledejte, co platí a odkud to víte.** Brain prohledá vaše znalostní knihovny, porovná záznamy a u odpovědi uvede zdroje. Když se zápisy rozcházejí, můžete si otevřít původní podklady.

> V knihovně zakázky najdi poslední schválené rozměry a podmínky změny termínu. U každého údaje uveď zdroj a datum. Co ještě potřebujeme ověřit?

Po poradě můžete Brainu předat zápis. Navrhne, které poznámky doplnit a co už v knihovně máte. Změny si před uložením projdete.

[Otevřít Regain Brain](https://brain.regain.cloud/) · [Prohlédnout plugin](plugins/regain-brain)

## Regain Mail

**Připravte odpověď, která navazuje na poslední domluvu.** Mail vyhledá zprávy ve schránce, kterou mu zpřístupníte. Můžete si nechat shrnout celé vlákno a připravit koncept.

> Najdi poslední e-mail o změně rozměrů. V konceptu potvrď přijetí změny, vypiš chybějící údaje a napiš, že termín ověříme s výrobou. Zatím nic neposílej.

Když se rozhodnete zprávu odeslat, zkontrolujete adresáty i text a odeslání potvrdíte.

[Otevřít Regain Mail](https://mail.regain.cloud/) · [Prohlédnout plugin](plugins/regain-mail)

## Jak začít

Potřebujete vlastní účet s přístupem k příslušné službě. Při přihlášení si vyberete, které knihovny nebo schránky smí asistent používat. Samotná instalace mu přístup k datům nedá.

### Claude Code

Přidejte tržiště a spusťte instalační příkaz pro vybraný plugin.

```text
/plugin marketplace add regain-cz/regain-plugins
/plugin install regain-brain@regain-plugins
/plugin install regain-mail@regain-plugins
```

V nabídce `/mcp` se přihlaste. Pro první kontrolu stačí požádat asistenta, aby vypsal dostupné knihovny nebo schránky.

### ChatGPT web

V nabídce **Pluginy** vyhledejte **Regain Brain** nebo **Regain Mail** a zvolte **Připojit**. Pokud plugin nevidíte nebo je označený jen pro desktop, předejte správci [návod pro webový ChatGPT](docs/SETUP.md#chatgpt-web). Přímý import tohoto repozitáře může být omezený na desktop.

[Další klienti a adresy MCP](docs/SETUP.md#other-clients) · [Správa tržiště](docs/SETUP.md#publish-updates-through-github)

## Co vám ve firmě bere čas?

Které informace váš tým pořád hledá a co potom ručně přepisuje? V Regainu stavíme AI agenty, automatizujeme firemní procesy a vyvíjíme software na míru. Pro první rozhovor stačí popsat jeden opakující se úkol.

**[Probrat svůj postup s Regainem](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=cs_footer#kontakt)** · [info@regain.cz](mailto:info@regain.cz)

---

[Dokumentace a licence](docs/SETUP.md#verification) · [Požadavky a scénáře](docs/BUSINESS_SPEC.md)
