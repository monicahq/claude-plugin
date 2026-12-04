# Monica for Claude

![Monica](.claude-plugin/icon.png)

Monica helps you keep your personal knowledge, relationships and belongings in a service you control. This plugin pairs four guided workflows with the hosted [Monica](https://monicahq.com/) MCP connector, so you can find, organise and update your information through conversation with Claude.

Maintained by Monica. This repository contains the Claude package source; a public repository does not imply approval or publication in Anthropic's directory.

## What you can do

- **Personal brain**: tell your story, remember personal and cultural tastes, maintain your writing voice, record facts and decisions, and keep context for ongoing projects in Knowledge.
- **Relationships**: resolve existing people, choose full or partial contacts, and connect family and friends without creating duplicate identities or inventing relationships.
- **Templates**: turn your needs into useful custom record layouts, with appropriate fields and a clear distinction between drafts, publication and existing records.
- **Everyday data**: retrieve and manage records, notes, possessions and reminders.

All skill instructions and examples are in English. Claude should converse and save requested content in your preferred language.

## Requirements and connection

You need a Monica account with MCP access enabled and the permissions required for your requests. This plugin uses the hosted service at `https://my.monicahq.com/mcp`, rather than arbitrary self-hosted instances. Access can extend across your account's authorised vaults.

On claude.ai and in Cowork, open the installed plugin's page, find **Connectors**, add or connect Monica, and sign in through Monica's OAuth flow. On Team or Enterprise, an Owner may need to add the connector before members connect their own accounts. If the connector is already installed, use the existing connection to the same endpoint. Claude Code connects to the server declared in `.mcp.json`; use `/mcp` to inspect its status and complete authentication when prompted.

The plugin contains no local MCP process, hooks, executable startup commands or API keys. Its skills ask Claude to use the declared Monica connector. Information needed for a request is retrieved from or sent to the hosted Monica service; Claude processes returned information under Anthropic's applicable terms and privacy policy. A requested write persists data in Monica. See [Monica's privacy policy](https://monicahq.com/en/privacy/) for service data handling and retention.

The plugin manages data: it does not buy goods, process payments, transfer money, send personal SMS messages or read contacts' private external accounts. A saved transaction is a record, not a transfer. Personal-brain notes are not automatically loaded into every chat, and a connection alone does not install these skills.

Disconnect the connector in Claude to stop using it there; access can also be revoked through connected assistants in Monica's security settings.

## Repository layout

- `.claude-plugin/plugin.json`: Claude manifest and publisher metadata.
- `.mcp.json`: the single remote Monica MCP connection.
- `skills/`: four workflows, references and Markdown starter templates.
- The directory icon is displayed at the top of this README.
- `assets/`: dark Monica icon.
- `docs/`: submission guidance, listing draft, review cases and validation evidence.

This package is adapted from [monicahq/chatgpt-plugin](https://github.com/monicahq/chatgpt-plugin). The workflow content is reused; OpenAI manifests, review extensions and `agents/openai.yaml` dependency files are not included. Keep shared workflow changes aligned between the two repositories.

## Validate and try locally

With Claude Code installed, run from the repository root:

```sh
claude plugin validate . --profile directory --strict
claude --plugin-dir .
```

In that session, inspect `/mcp` and try `/monica:personal-brain`, `/monica:manage-relationships`, `/monica:design-templates` or `/monica:manage-data`. Live operations use your connected account; use a dedicated test account with fictional records when evaluating writes.

The CLI checks do not replace the directory's validation, security review or behavioral testing. The owner reports that the hosted MCP already works in Claude; this newly packaged plugin still needs live skill testing. See [validation evidence](docs/VALIDATION.md).

## Generate a ZIP for a private test upload

The directory submission uses this GitHub repository, not a ZIP. To test a private upload in Claude, generate an archive of the committed source with Git, from the repository root:

```sh
mkdir -p dist
git archive --format=zip --output=dist/monica-0.1.0-claude.zip HEAD
```

For the current version, this writes `dist/monica-0.1.0-claude.zip`. ZIP files and `dist/` are ignored by Git. The archive contains the files tracked in the current commit, including `.claude-plugin/plugin.json`, `.mcp.json`, skills, icons, documentation and this README at its root. `.git/` and ignored local files are excluded. Commit package changes before regenerating it; adjust the filename when the manifest version changes.

On claude.ai, open your plugins and choose **Add > Upload plugin**, then select the generated archive. Open the installed plugin, connect Monica and verify all four skills are available. These commands do not upload or publish anything.

## Submit to the directory

Use [the developer portal](https://claude.ai/directory/manage), choose **Submit new > Plugin bundle**, and enter:

- Repository: `https://github.com/monicahq/claude-plugin`
- Plugin path: leave empty (the plugin is at the repository root).
- Branch: `main` (or leave empty to follow the default branch).

Connect a GitHub account with push access, run **Validate**, fix required findings, review listing and data handling answers, and complete the policy acknowledgements before submitting. Keep passwords and reviewer credentials out of this repository.

Anthropic also asks product authors to submit the remote server separately as an **MCP connector** from the same Claude organisation, using the same endpoint. See [submission instructions](docs/SUBMISSION.md) and the [official publishing guide](https://claude.com/docs/directory/publish). Repository creation does not submit or publish either listing.

## Support and legal

- [Website](https://monicahq.com/)
- [Support](https://monicahq.com/en/support/) or support@monicahq.com
- [Privacy policy](https://monicahq.com/en/privacy/)
- [Terms of service](https://monicahq.com/en/terms/)

The package declares the same AGPL-3.0-or-later license as the Monica ChatGPT package.
