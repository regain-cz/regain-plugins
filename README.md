# Regain Plugins

Install **Regain Brain** for cited research or **Regain Mail** for email. Each service uses personal OAuth. Each source directory includes Claude Code and Agent Plugins manifests, shared skills and a remote MCP connection.

| Package | What you can do | MCP endpoint |
| --- | --- | --- |
| [Regain Brain](plugins/regain-brain) | Search libraries, cite sources and review proposed changes | https://brain.regain.cloud/mcp |
| [Regain Mail](plugins/regain-mail) | Work with authorized mailboxes and review outgoing mail | https://mail.regain.cloud/mcp |

## Claude Code

Add the marketplace, then run the install command for each service you want.

```text
/plugin marketplace add regain-cz/regain-plugins
/plugin install regain-brain@regain-plugins
/plugin install regain-mail@regain-plugins
```

Open `/mcp` to authenticate. Ask the assistant to list accessible libraries or mailboxes to check the connection without writing data.

## ChatGPT web

Importing the repository root in ChatGPT can produce [desktop-only plugins](https://learn.chatgpt.com/docs/enterprise/plugin-management#desktop-only-plugins). For web use, build from the same sources with an approved app for each selected service.

1. In the target workspace, open each existing app and verify its HTTPS endpoint against the table. If missing, register a [custom OAuth MCP connection](https://developers.openai.com/plugins/deploy/connect-chatgpt) and review access. Each member signs in individually. Keep the underlying app available to the relevant roles.
2. Copy the verified app IDs into the corresponding environment variables below. For a detail URL ending in `plugin_asdk_app_…`, remove only `plugin_`. Never use an OAuth secret, bearer token or a marketplace plugin ID. The builder checks syntax and uniqueness. Only the administrator can verify app ownership and access.
3. Run with Python 3.9+ from the source directory. Use a new private destination outside the repository. Omit a service flag to build a subset.

```sh
python scripts/build_chatgpt.py ../private-web-export --brain "$BRAIN_APP_ID" --mail "$MAIL_APP_ID"
```

4. Use **one** delivery method. Upload the individual ZIPs in Admin → Plugins, or copy the generated `catalog` directory to `regain` in a private workspace GitHub repository and sync path `regain` on main. For migration, edit the existing marketplace source to preserve matching plugin IDs. Keep all generated files private. A ZIP upload is a snapshot. Rebuild on every release. Keep a single source per plugin in the target workspace. A GitHub-managed plugin may need a migration before switching sources.
5. Check the installed plugin on the web with the desktop client closed. Verify personal OAuth and a read-only list of libraries or mailboxes. Verify denial for an unauthorized account. Retire the prior listing only after verification, without disabling the backing app.

Run `python -B -m unittest discover -s scripts -p test_chatgpt.py -v` for packaging and isolation checks. Tests use synthetic IDs. A private app reference works only where that app is available. The builder cannot register an app, approve it or publish it globally.

### Publish updates through GitHub

For an existing private marketplace with that generated layout, run `python -B scripts/publish_web.py OWNER/REPO` from a clean checkout of the shared GitHub main branch. Review the preview and append `--push` to publish a fast-forward update. Requires Git, Python and authenticated GitHub CLI access to both repositories. Each target retains its app bindings. Review removed files manually. The publisher leaves other entries alone and skips identical builds. Sync the target marketplace in ChatGPT to pick up the release immediately.

## Other clients

Use the package directory in a client that supports Agent Plugins and remote MCP over Streamable HTTP. Availability depends on client support and workspace approval. If configuring MCP directly, use the endpoint above. Avoid duplicate connections. Direct MCP configuration alone does not install the skills.

Sign in with your own account in the browser. Review the selected resources and permissions before granting access. Never share credentials or authorization codes in chat. Installing a plugin grants no access to service data.

## Verification

Run `claude plugin validate .` from the repository root and `claude plugin validate plugins/regain-brain` for Brain. Repeat for Mail. Compare each package's two MCP manifests with the table above. Validate plugin.json and mcp.json against their declared schemas. Test installation in a separate profile.

See [requirements and acceptance scenarios](docs/BUSINESS_SPEC.md). The MIT license declared by Regain Brain applies to that package only. This catalog grants no additional license for Mail.
