# Validation evidence

Prepared on 4 December 2026 from monicahq/chatgpt-plugin commit 9540846.

## Local checks

- Claude Code 2.1.337: `claude plugin validate . --profile directory --strict` passes. The validator detects the remote Monica HTTP server and all four skills.
- The skills directory passes the component validator (`claude plugin validate skills --strict`); all four SKILL.md frontmatter blocks are also parsed with PyYAML and checked against their directory names.
- Skill bodies, references and starter templates are retained from the ChatGPT source; OpenAI-specific agent dependency files are excluded.
- Generate a test ZIP from the committed source with git archive as documented in the README. No build script is shipped in the plugin.
- The current light and dark PNGs are copied from the source package unchanged.
- Generated ZIPs, operating-system files, caches and credentials are excluded from Git.

The CLI also suggests a marketplace install line when no marketplace is supplied. This repository is a single plugin submitted directly to the directory; it does not declare a marketplace. Local loading and ZIP upload instructions are provided instead.

## Still unverified

- The owner reports an existing working Monica MCP connection in Claude. The agent has not run live authenticated calls during this preparation.
- Loading and behavioral evaluation of the newly adapted skills in Claude chat, Cowork and Claude Code.
- Every live tool's titles, annotations and behavior against Anthropic's connector requirements.
- Directory validation, name availability, security scans, submission, review and publication.
- Data handling and policy acknowledgements must be completed by the authorised publisher based on actual service practices.

Representative review cases in review-cases.json are not claimed as passed in Claude. The existing ChatGPT recording is not a Claude demonstration.

## Portal feedback correction, 4 December 2026

The portal blocked build.py because scripts are accepted only from Verified
organisations. Removed the script rather than renaming or disguising it. The
README now uses git archive for optional test packaging. Declared the listing
artwork in the manifest. Retained
privacyPolicyUrl: the portal explicitly states that it reads this field for
the listing and that the Claude Code warning needs no action. Re-validation
of the corrected commit in the portal remains required.

The next portal run flagged a file reference in README.md and removed it. Both
manifest warnings explicitly say no action is needed and are retained for
the listing. The corrected commit still requires portal re-validation.

The automated review then required a new plugin to ship only the artwork
declared in the manifest, with no text naming or displaying it. Removed the
second artwork file and the README and listing text that referred to the
artwork. The corrected commit still requires portal re-validation.
