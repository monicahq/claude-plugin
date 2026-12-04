# Submit Monica to Claude

## Plugin bundle

1. Use the Claude account or organisation that should own the listing long term. A paid plan is required; on Team or Enterprise, use the appropriate Owner or delegated directory role.
2. Connect GitHub in that Claude organisation, using an account with push access to monicahq/claude-plugin.
3. Open https://claude.ai/directory/manage and select Submit new > Plugin bundle.
4. Repository: https://github.com/monicahq/claude-plugin. Plugin path: empty. Tracked branch: main.
5. Select Validate. Validation applies to the inspected commit; repeat after pushing corrections.
6. Inspect listing details read from the manifest and README.
7. Answer data handling questions truthfully for the hosted service. Notes, contacts and belongings can contain personal data. Do not infer legal declarations about children, retention or sensitive data from technical capabilities.
8. Supply the review contact, complete the required acknowledgements, review the chosen update/publication settings and submit when authorised.
9. Track validation, scans and reviewer feedback in the same submission. Approval and publication are separate; follow the publication controls shown for this listing.

## Remote MCP connector

Submit the server separately from the same Claude organisation, even though the bundle references it. Use https://my.monicahq.com/mcp. Reuse the existing working Claude connection when offered.

Work through Connection, Tools, Listing, Use cases, Company, Authentication, Data handling, Test & launch, Compliance and Review and submit. Verify tool titles and annotations in the live catalog and test every tool before making the portal's test declaration. The existing connection is evidence of connectivity, not evidence that every tool has passed.

Monica uses OAuth for account access and supports Dynamic Client Registration. Public discovery is at https://my.monicahq.com/.well-known/oauth-authorization-server. Endpoints:

- Authorize: https://my.monicahq.com/oauth/authorize
- Token: https://my.monicahq.com/oauth/token
- Registration: https://my.monicahq.com/oauth/register
- Scope: mcp:use

Do not copy OpenAI-specific auth extensions into .mcp.json or embed credentials. Configure the connector through Claude's supported authentication flow. Do not paste account credentials into a public listing; follow Anthropic's current reviewer-access instructions if requested.

## Behavioral checks

The eight cases in review-cases.json were adapted from the ChatGPT preparation. Each includes an English prompt and a description of fixtures or expectations. They are not claimed as Claude passes. Start each case in a new chat, run P5 after P1, and use the dedicated Plugin Review vault with existing Alice Martin and Regis OpenAI contacts. The latter represents the account holder. Tastes and relatives in the cases are explicitly fictional. Reuse existing identities; reset only demo-created artifacts as needed. These checks cover representative workflows and do not replace testing every exposed MCP tool.

Test core retrieval/writes, partial contacts and shared child identity, template draft behavior, possessions, persistence across chats, refusal of unsupported transfers/SMS/Instagram access, error recovery and existing-note preservation. Record actual outcomes and evidence without secrets. Do not run these writes against unrelated personal records.

A ChatGPT demo recording exists at https://youtu.be/VGLVnYKr_Ck. It demonstrates the ChatGPT flow and must not be presented as proof of Claude plugin testing.

## References

- https://claude.com/docs/directory/publish
- https://claude.com/docs/plugins/build
- https://claude.com/docs/plugins/submit
- https://claude.com/docs/plugins/pre-submission-checklist
- https://claude.com/docs/connectors/building/submission
- https://claude.com/docs/connectors/building/review-criteria
