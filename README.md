# AttuneMail skills

[Download the email editor ZIP](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip) · [Read the email skill](plugins/attunemail/skills/attunemail-email-editor/SKILL.md) · [Support handoff](#attunemail-support-handoff)

## Email editor

Ask how to use AttuneMail, get feedback on a design or edit a campaign or workflow email. The `attunemail-email-editor` skill includes 15 [product guides](plugins/attunemail/skills/attunemail-email-editor/references/automations.md). Installation gives the assistant no access to your workspace.

### Ask for help

No key or email link is needed for general questions. Try either of these.

> $attunemail-email-editor How do I import a CSV without mailing anyone who opted out?

> $attunemail-email-editor How can I test a welcome workflow without delivering email?

The assistant can explain where to go, what to check and how to resolve common problems. It cannot see your workspace, usage or delivery history from these guides.

### Install the skill

Choose one method. The **AttuneMail** catalogs below are hosted in this repository. They are separate from the public directories run by OpenAI and Anthropic.

- **ChatGPT** — In a workspace with skill uploads enabled, go to **Plugins → Skills → Add → Upload from your computer**. Choose the [skill download](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip). The [SKILL.md file](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/plugins/attunemail/skills/attunemail-email-editor/SKILL.md) is also available on its own. [ChatGPT instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** — Open **Plugins → Add → Upload plugin** and select the same ZIP without extracting it. In the older layout, go to **Customize → Skills**. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- **ChatGPT desktop and Codex** — With the Codex CLI installed, add the [custom catalog](https://developers.openai.com/plugins/build/plugins) and install the plugin. Restart the desktop app to refresh the Plugins directory.

```sh
codex plugin marketplace add AttuneMailHQ/attunemail-skills
codex plugin add attunemail@attunemail-hq
```

**Claude Code** — Install from our [GitHub marketplace](https://code.claude.com/docs/en/plugin-marketplaces) in a Claude Code session.

```text
/plugin install attunemail --marketplace AttuneMailHQ/attunemail-skills
```

**Other compatible agents** — Install just the email editing skill with the Skills CLI.

```sh
npx skills add AttuneMailHQ/attunemail-skills --skill attunemail-email-editor
```

### Edit a draft

The standalone skill is named `attunemail-email-editor`. In Codex and Claude Code, the plugin lists it as `attunemail:attunemail-email-editor`. If your assistant asks you to choose a skill, select the name that matches your installation. In Claude Code you can start with `/attunemail:attunemail-email-editor`.

1. For direct edits, connect a compatible MCP client to `https://www.attunemail.com/v1/mcp` over Streamable HTTP. Use a dedicated key with **Edit email content** permission. Configure the key in the client's secure connection settings. Keep keys out of prompts. Only `get_email` and `update_email` are needed. [Connection guide](https://www.attunemail.com/docs/api-reference)
2. In a campaign draft, open **Message**. For a paused campaign, choose **Duplicate as draft** first. For a workflow, choose **Edit workflow**, select the step and choose **Edit email**.
3. Select **Edit with your AI**, choose your connection, describe the request and choose **Copy prompt**. Paste it into the connected assistant. You can also choose **Copy email link** and type your own request.
4. Ask for feedback to get suggestions without saving. Ask for a change to save the draft and verify the result. A subject edit keeps the design. A changed body becomes HTML. Review your draft in AttuneMail. Only **Update workflow** applies changes to new arrivals. The skill never sends, schedules or publishes.

> $attunemail-email-editor Make the opening shorter in this draft. Keep the offer, links and personalization intact. Save only this draft and verify the result. [Paste the email link here]

If your assistant has no compatible connection, use **Copy instructions** and supply only the HTML you want to share. The assistant can return complete HTML for manual review. A link alone grants no access.

## AttuneMail support handoff

Prepare a private, four-line handoff for the teammate taking over a support conversation. Start with a redacted ticket note. For live context, the skill can use one read-only AttuneMail customer lookup. It never sends email, saves a draft or changes a task.

### Install

```sh
npx skills add AttuneMailHQ/attunemail-skills --skill attunemail-support-handoff
```

### Try it with a fictional ticket

No account or API key is needed for this example.

> Use attunemail-support-handoff with these notes only. A customer asked for export instructions. The support team has an open task to send the steps by January 3 at 10:00 UTC. A later reply says the export worked.

A useful handoff would flag the conflict before anyone sends a duplicate reply.

> **Request** — The customer asked for help exporting data, according to the ticket notes.
>
> **Open work** — The support team owns the instructions, due January 3 at 10:00 UTC.
>
> **Verify** — The customer reported success while the task was still open.
>
> **Next step** — Check whether the customer still needs the instructions before following up.

### Connect AttuneMail for live lookups

1. In AttuneMail, open **Settings → Connected accounts → API keys and AI agents → Manage API keys**. A workspace owner or admin can create a dedicated live key with **Read** permission.
2. Connect an MCP client to `https://www.attunemail.com/v1/mcp` using Streamable HTTP. Store the key in the client's credential store and configure the `X-API-Key` header there. Keep keys out of chat and source control.
3. If the client supports tool restrictions, enable only `find_customer`. Ask for a handoff using one exact email address or a saved AttuneMail customer ID in the intended workspace.

The lookup includes recent activity and open tasks. The skill flags missing information and keeps the handoff in the current chat. Use a workspace and chat approved for the customer data involved.

[Read the skill](skills/attunemail-support-handoff/SKILL.md) · [View the license](skills/attunemail-support-handoff/LICENSE.txt) · [AttuneMail API and MCP setup](https://www.attunemail.com/docs/api-reference)
