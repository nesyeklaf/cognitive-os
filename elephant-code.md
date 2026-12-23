# Skills and prompts in Elephant

[Elephant](https://github.com/nesyeklaf/elephant-code) is a fork of T3 Code. This guide installs the [skills](skills/) and [prompts](prompts/) from this repository on a computer that runs Elephant, and keeps them up to date.

| | Skills | Prompts |
|---|---|---|
| Used by | your agents, inside and outside Elephant | chats in Elephant |
| Called with | `$review` or `$skill:review` | `$prompt:explain` |
| Stored in | `~/.agents/skills` | Elephant's settings |
| Managed in | **Settings → Skills** | **Settings → Prompts** |

Both belong to the computer that runs the chat. Repeat the installation on each one. A phone or browser connected to that computer uses what is installed there.

## Skills

### Install

You need Node.js. This installs every skill for Codex, Claude Code and other agents that read `~/.agents/skills`:

```sh
npx skills add nesyeklaf/cognitive-os -g -a codex claude-code -s '*' -y
```

An existing skill with the same name may be replaced. To install only some, name them: `-s review unslop`.

Then open **Settings → Skills** in Elephant. If it reports missing links, choose **Repair links**. This also links the skills for Antigravity. Run **Restart agent session** from the command palette in chats that are already open.

### Manage

- **Switch off** hides a skill from your agents. Elephant moves it to `~/.agents/skills-off`. Switch it on to move it back.
- **Auto-load** decides whether an agent may start the skill by itself. When it is off, the skill runs only when you call it.
- **Edit** changes the installed copy on this computer. To keep a change and share it, make it in this repository.
- **Delete** removes the folder for good.

### Update

```sh
npx skills check -g
npx skills update -g -y
```

**An update can undo what you changed in Elephant.** With skills CLI 1.12.2 it:

- installs a skill you switched off again, so agents can use it
- restores a skill you deleted in Elephant
- replaces your edits, including the Auto-load setting, when the skill changed in this repository

To keep a skill switched off, switch it off in Elephant **first**. Then take it off the update list:

```sh
npx skills remove -g -s <name> -y
```

The copy in `skills-off` stays, and you can still switch it on. It no longer gets updates. If you run the command while the skill is on, it deletes the skill. Use that to remove a skill permanently.

If an update already brought a skill back, it exists in both folders and Elephant reports a conflict. Delete `~/.agents/skills-off/<name>`, then switch the skill off again.

## Prompts

Each file in [`prompts/`](prompts/) is one prompt. The file name is the prompt name, the header holds the title and description, and the rest is the prompt text.

| Prompt | Use it to |
|---|---|
| [`$prompt:clarify`](prompts/clarify.md) | turn a vague idea into a concrete goal |
| [`$prompt:control`](prompts/control.md) | decide important questions yourself while the agent works |
| [`$prompt:prototype`](prompts/prototype.md) | test one assumption with a throwaway prototype |
| [`$prompt:explain`](prompts/explain.md) | get the last answer or a topic in plain language |

### Install

Clone this repository on the computer, open it as a project in Elephant and send this to an agent:

```text
Save every file in prompts/ with t3_prompt_save. Use the file name without .md as
the name, and title and description from the header. Copy the text below the header
word for word as the body. First list the saved prompts with t3_prompt_list and ask me
before you replace one with the same name.
```

You can also do it by hand. In **Settings → Prompts**, choose **New prompt** and copy the name, title, description and text from the file.

### Manage

- **Use** a prompt by typing `$prompt:<name>` in a message. Type `:` and choose a prompt from the list to insert its text and edit it before sending.
- **Create, edit or delete** prompts in **Settings → Prompts**.
- **Save as skill** creates a skill from a prompt. The prompt stays.

### Update and share

Elephant doesn't sync prompts with this repository. After you pull changes, send the install message again. A prompt removed from `prompts/` stays in Elephant until you delete it there.

To share a prompt you changed in Elephant, copy it into `prompts/<name>.md`, commit and push. This repository is public, so leave out secrets and private details.

Don't copy Elephant's whole `settings.json` to another computer. It also holds that computer's providers and MCP servers, and may contain credentials.
