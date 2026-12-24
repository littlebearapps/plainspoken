# Claude Code specifics for register-check

- The model can start it with the Skill tool, or the person can type `/plainspoken:register-check`.
- For the check alone, with no write pre-approved: `/plainspoken:read-only register-check <file>` (`skills/read-only/`).
- It can run the CLI and write only `.plainspoken/drafts/*`. Pasted text is saved there first so the checker has a
  file to read. If that write is refused, check the text as given and report the lint step as skipped.
- `${user_config.profile}` may stay as the literal text when the plugin loads with `--plugin-dir`. The CLI treats the
  literal as the shipped default profile, so the check still runs. See `docs/claude-code-facts.md`, section 3.
- Plugin options may not reach the shell the commands run in, so pass the profile on the command line
  (`--plugin-profile '${user_config.profile}'`). See `docs/claude-code-facts.md`, section 4.
- The skill never sends, so there is nothing to approve beyond the two permissions above. A request to send the
  draft is outside it.
