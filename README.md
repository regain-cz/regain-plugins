<a href="https://regain.cz/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=regain_plugins&amp;utm_content=en_logo#uvod">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/regain-dark.svg">
    <img alt="Regain" src="assets/regain-color.svg" width="172">
  </picture>
</a>

**English** · [Česky](README.cs.md)

# Your business, connected to AI.

Regain plugins connect the tools your team uses every day to Claude Code and ChatGPT. Choose the plugins you need, sign in with your own account and decide what your assistant can access.

[Get started](#get-started) · [Explore Regain projects](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=en_projects#projekty) · [Talk to Regain](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=en_intro#kontakt)

## How a team handles a last-minute change

**“Can you still deliver by Friday if we change the dimensions today?”**

Before you promise a date, you need to know what was agreed and what production still needs to confirm. **Regain Brain** finds the relevant records and cites the sources. **Regain Mail** finds the email thread and drafts a reply for your approval.

## Regain Brain

**Check what was agreed and see the evidence.** Brain searches the knowledge libraries you choose and compares records. When notes disagree, you can follow the citations back to the original sources.

> Find the last approved dimensions and the rules for rescheduling in the project library. Cite the source and date for each point. What do we still need to verify?

After a meeting, give Brain your notes. It can identify what the library already covers and suggest updates for you to review before saving.

[Open Regain Brain](https://brain.regain.cloud/) · [Explore the plugin](plugins/regain-brain)

## Regain Mail

**Pick up where the conversation left off.** Find messages in an authorized mailbox, summarize the thread and prepare a draft.

> Find the latest email about the new dimensions. Draft a reply acknowledging the change, listing any missing details and explaining that we’ll check the date with production. Leave it as a draft.

When you’re ready to send, review the recipients and message and approve sending.

[Open Regain Mail](https://mail.regain.cloud/) · [Explore the plugin](plugins/regain-mail)

## Get started

You need your own account with access to the service. Choose which libraries or mailboxes to share when you sign in. Installing a plugin alone grants no access to your data.

### Claude Code

Add the marketplace and run the install command for the plugin you want.

```text
/plugin marketplace add regain-cz/regain-plugins
/plugin install regain-brain@regain-plugins
/plugin install regain-mail@regain-plugins
```

Sign in through `/mcp`. Ask the assistant to list your available libraries or mailboxes to check access.

### ChatGPT web

In **Plugins**, find **Regain Brain** or **Regain Mail** and select **Connect**. If the plugin is missing or marked desktop only, share the [web setup guide](docs/SETUP.md#chatgpt-web) with your admin. Importing the repository root directly can restrict use to desktop.

[Other clients and MCP endpoints](docs/SETUP.md#other-clients) · [Marketplace updates](docs/SETUP.md#publish-updates-through-github)

## What takes up your team’s time?

What does your team keep looking up and copying by hand? Regain builds AI agents, automates business processes and develops custom software. Tell us about one recurring task you’d like to simplify.

**[Talk to Regain about your workflow](https://regain.cz/?utm_source=github&utm_medium=referral&utm_campaign=regain_plugins&utm_content=en_footer#kontakt)** · [info@regain.cz](mailto:info@regain.cz)

---

[Documentation and licensing](docs/SETUP.md#verification) · [Requirements and scenarios](docs/BUSINESS_SPEC.md)
