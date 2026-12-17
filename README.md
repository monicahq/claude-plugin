# Monica for Claude

Monica helps you keep your personal knowledge, relationships and belongings in a service you control. This plugin pairs four guided workflows with the hosted [Monica](https://monicahq.com/) MCP connector, so you can find, organise and update your information through conversation with Claude.

Maintained by Monica. A public repository does not imply approval or publication in Anthropic's directory.

## What you can do

- **Personal brain**: tell your story, remember personal and cultural tastes, maintain your writing voice, record facts and decisions, and keep context for ongoing projects in Knowledge.
- **Relationships**: resolve existing people, choose full or partial contacts, and connect family and friends without creating duplicate identities or inventing relationships.
- **Templates**: turn your needs into useful custom record layouts, with appropriate fields and a clear distinction between drafts, publication and existing records.
- **Everyday data**: retrieve and manage records, notes, possessions and reminders.

All skill instructions and examples are in English. Claude should converse and save requested content in your preferred language.

## Requirements and connection

You need a Monica account with MCP access enabled and the permissions required for your requests. This plugin uses Monica's hosted service, rather than self-hosted instances. Access can extend across your account's authorised vaults.

Open the plugin's page in Claude, find **Connectors**, connect Monica and sign in with your Monica account. On Team or Enterprise, an Owner may need to add the connector before members connect their own accounts. If Monica is already connected, the plugin uses that connection.

Information needed for a request is retrieved from or sent to the hosted Monica service; Claude processes returned information under Anthropic's applicable terms and privacy policy. A requested write persists data in Monica. See [Monica's privacy policy](https://monicahq.com/en/privacy/) for service data handling and retention.

The plugin manages data: it does not buy goods, process payments, transfer money, send personal SMS messages or read contacts' private external accounts. A saved transaction is a record, not a transfer. Personal-brain notes are not automatically loaded into every chat, and connecting Monica alone does not add these workflows.

Disconnect the connector in Claude to stop using it there. You can also revoke Claude's access from your Monica account.

## What the Monica tools can do

The Monica MCP server exposes tools that read and change your account. In plain words, besides reading and creating records, they can:

- **Delete**: contacts (one or several at once), relationships, reminders, keep-in-touch rhythms, groups and group notes, life events, Knowledge notes, folders and lists, possessions and their records (loans, valuations, transactions, insurance, maintenance, tags), custom record types, templates, value lists and locations. Most deletions are permanent: Claude cannot bring back a deleted contact or possession, and emptying the trash or deleting a trash item cannot be undone. Each change is written to your account log.
- **Publish**: a new version of a template, which changes the layout of records that use it.
- **Send**: for administrators of the Monica service only, replies to support requests, emailed to the user who asked. For everyone: a support request or a message to Monica's support team (a person reads it and replies by email); a testimonial about Monica, published on monicahq.com only with your explicit consent and after review; and a short problem report about a tool that failed (see below).
- **Change membership**: add or remove contacts from a group in your vault. This changes how your records are organised, not who can access your account.

The tools do not pay, send email or SMS to your contacts, or grant other people access to your account.

**Problem reports.** When a Monica tool fails or is missing, Claude may offer to send a short report to Monica's administrators with `submit-feedback`. It is sent only if you agree. The report names the tool and describes the error; it does not contain your conversation, its history or a summary of it, and names, dates and other details from your vault are replaced by placeholders.

## Support and legal

- [Website](https://monicahq.com/)
- [Support](https://monicahq.com/en/support/) or support@monicahq.com
- [Privacy policy](https://monicahq.com/en/privacy/)
- [Terms of service](https://monicahq.com/en/terms/)

The workflows are adapted from [monicahq/chatgpt-plugin](https://github.com/monicahq/chatgpt-plugin); keep shared workflow changes aligned between the two repositories. The package declares the same AGPL-3.0-or-later license as the Monica ChatGPT package.
