---
disable-model-invocation: true
name: persistence
description: >-
  Explicit $persistence selects where to deliver one requested artifact. It does not choose skills or redirect implementation changes.
---

# Deliver one requested artifact

Apply an explicit mode to this output only. Otherwise follow the project's established location. Use chat when no artifact is requested. Keep the original scope and stopping point. A follow-up question does not authorize saving an earlier answer.

- `chat` returns the answer inline without files.
- `ephemeral` creates a unique private draft in the system temporary directory. Mention that it may be cleaned up.
- `local` saves a private file outside the repository. Prefer `$XDG_DATA_HOME/cognitive-os/<project>/` or `~/.local/share/cognitive-os/<project>/`. Use a safe project basename.
- `repo` uses the requested path or the project's existing convention. Follow permitted links to the artifact index when location matters. Clarify contradictory or unknown targets before writing.
- `external:<provider>` prepares a draft for the named service. Require the exact target, a permitted tool and explicit approval of the action and content before sending.

Protect secrets and private notes. Use descriptive names, restrict private files to their owner and create new files exclusively. Update existing files only as requested. Verify the saved result before reporting its path. Say when a save failed or cannot be confirmed. Never silently change destinations. A mode alone grants no permission to commit, push or publish.
