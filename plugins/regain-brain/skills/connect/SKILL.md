---
name: connect
description: Guide a new or returning user through Regain Brain connector sign-in, OAuth consent, and a read-only connection check. Use when asked to connect Regain Brain, log in, reconnect, or diagnose missing library access.
---

# Connect Regain Brain

Guide the user in their language. Give the next action and wait for its result before moving to the next step. Use the known client or ask whether they are in Claude Code, ChatGPT or Codex if its identity matters and is unclear. If `list_libraries` is available, check it first to avoid an unnecessary sign-in. Handle a successful empty result separately from an authorization failure.

## Start sign-in in the client

- **Claude Code.** Ask the user to open `/mcp`, choose `plugin:regain-brain:regain-brain` and select **Authenticate**. If the entry is missing, check that `regain-brain@regain-plugins` is installed and enabled in `/plugin`, then reload plugins or start a new session. Use the existing Regain Brain entry if the user already configured it directly. [Claude Code MCP sign-in](https://code.claude.com/docs/en/mcp#authenticate-with-remote-mcp-servers)
- **Codex desktop.** Ask the user to open **Settings → MCP servers**, find `regain-brain` and choose **Authenticate** when offered. Check the installed plugin and reload the client first if the server is absent. If the user needs a direct connection, use the **Streamable HTTP** server URL `https://brain.regain.cloud/mcp`. Reuse an existing entry for that URL. [Codex MCP setup](https://learn.chatgpt.com/docs/extend/mcp#connect-codex-to-an-mcp-server)
- **Codex CLI.** When asked for terminal steps, use `codex mcp list` to identify the configured Regain Brain server name and ask the user to run `codex mcp login <name>` locally. The package uses `regain-brain`.
- **ChatGPT.** Use the connection offered by the host if available. If the workspace does not offer remote MCP, ask its administrator about availability. Never use another person’s connection.
- **Other clients.** Refer the user to **Připojit asistenta** in the [Regain Brain web app](https://brain.regain.cloud) for its client-specific instructions.

## Complete the browser steps

1. A user who has never signed into Regain Brain should accept their private invitation and finish enrollment first. If they have no invitation, direct them to the person managing their intended library. Then restart connector sign-in from the client. Never ask them to share their invitation, authentication codes, callback URL or credentials in chat.
2. The user signs in on `brain.regain.cloud` using a method available to their account. In the consent form, check the signed-in account and client. To limit access, choose **Jen k vybraným** and tick the intended libraries. The all-libraries option also includes future grants. If the account has no libraries yet, explain that choice and let the user decide whether to connect now or wait for a library grant. Read access covers search and source reading. Leave optional write access off unless the user intends to save changes and has edit access where needed. The user makes these choices and selects **Povolit připojení** in the browser.
3. Ask the user to return to the client after the browser reports completion. If the tools are still absent, reload the client or start a new session. An expired or canceled attempt can be restarted from the client when the user is ready.

## Verify from the requesting client

- Call Regain Brain `list_libraries` once the user has returned. A successful response verifies the connection even when the list is empty. Report the connection and the count. Show the library names if requested. This check reads only library metadata.
- If a particular library is missing after a successful call, check whether it was in the consent selection and whether the same account has access in the web app. Reconnect for a broader consent selection only if the user wants it. For missing account access, direct the user to the library manager.
- If the call requests authentication, return to that client's sign-in step. If the tool is unavailable in this session or fails for another reason, report that verification is pending and explain the actual blocker. Keep setup separate from any later research or save request.
