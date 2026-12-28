# Repository instructions

## AI code review before merge and deployment

- After opening a pull request, run an AI code review of its full diff yourself, without waiting to be asked. This applies to every coding agent. Use whatever review your tool offers, preferably in a fresh context or by a separate agent that did not write the change. Otherwise reread the full diff as a separate pass.
- Look for bugs, regressions, security and data-access problems, and conflicts with this file and the specifications. Fix each valid finding in the same pull request, or record in its description why you left it.
- If the content of the pull request changes after the review, review the new changes before merging.
- Record the result in the pull request description: the reviewed commit, the findings and how each was resolved. Never claim a review that did not run.
- Merge only after the review is complete and every valid finding is fixed or explained in the description. Deploy only reviewed and merged changes. This also applies to manual deployments and to pushes to a branch that deploys automatically. A passing review does not itself authorize a merge or a deployment. Existing approval rules still apply.

## Business requirements and user scenarios

- Before implementing a requested change, compare it with accepted requirements, mapped scenarios, acceptance criteria and applicable constraints. Resolve every conflict **before implementing the affected behavior**. Correct it independently only when the resolution is unambiguous and preserves requirement meaning. Otherwise explain the conflict and its consequences, ask the requester for a decision and wait for an explicit answer. Do not silently override requirements or infer a decision from silence. An explicit change of requirement by the requester is a decision. Record it and update affected mappings before implementing. Continue independent work.
- Maintain `docs/BUSINESS_SPEC.md` in the same change as every functional increment. Create it if missing. Give each requirement a stable ID, the affected role, the problem and intended outcome. Record why the chosen behavior fits, material constraints and the trade-offs behind important decisions.
- Map each requirement to named user scenarios by stable IDs and back. Cover normal paths, relevant failures and permission boundaries. State the preconditions, action, observable result and acceptance criteria. Link to relevant feature and technical specifications and verification evidence. Distinguish proposed, accepted, implemented and verified behavior and record remaining gaps. Never invent business intent or evidence.
- At the end of **every interaction**, report in the final reply every unresolved discrepancy you encountered between documentation and implementation. Identify the conflicting sources, expected and actual behavior, impact and decision needed. Keep unresolved items in the specification until resolved.
- You may independently correct a discrepancy only if the intended correction is unambiguous and preserves the meaning of the requirement. Otherwise leave the disputed behavior and requirement intact and request a decision. Neither code nor documentation automatically wins. Continue unrelated work.

## Public source and private ChatGPT marketplaces

- Keep the marketplace tagline and social preview independent of the current product list. Publish only Regain components approved for public release. Use the local Git identity for commits. Keep private repository history separate.

- Keep one source package per service under `plugins/`. The shared repository may include `scripts/build_chatgpt.py`, `scripts/publish_web.py` and `scripts/test_chatgpt.py`. Keep them workspace-independent and use synthetic IDs in examples and tests. Keep the Python tools under `scripts/` and run the documented commands from the repository root.
- Keep real workspace and app IDs, customer names, private repository URLs, generated `.app.json` files, ZIPs and workspace catalogs out of the shared repository, including its commit history and release assets. Never commit credentials, OAuth codes or tokens, even to a private marketplace. Use the operator's authenticated Git and GitHub CLI.
- For ChatGPT web, verify each approved app and its endpoint in the target workspace. Build outside this checkout. Keep the generated catalog in the target's private GitHub repository under `regain/`. Preserve one entry per service and its existing app binding. Direct MCP manifests belong in the shared client packages and can trigger desktop-only classification in ChatGPT imports.
- Before a release, review the staged diff for private data and run `python -B -m unittest discover -s scripts -p test_chatgpt.py -v`. Before making the repository public, also audit Git history and release artifacts. Publishing source code does not authorize publishing workspace configurations.
- To update a GitHub-managed marketplace, use a trusted clean checkout of the published main revision. Preview with `python -B scripts/publish_web.py OWNER/REPO`. Verify the private target and changes before adding `--push`. Check the synchronized revision and web connection in ChatGPT. See [release instructions](docs/SETUP.md#publish-updates-through-github) and [BR-12](docs/BUSINESS_SPEC.md).
