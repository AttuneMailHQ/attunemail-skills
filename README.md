<img align="right" src="plugins/attunemail/assets/icon.png" width="42" height="42" alt="">

# AttuneMail skills

Ask your AI assistant how to use AttuneMail, [edit a campaign or workflow email](#edit-a-draft) or [prepare a support handoff](#attunemail-support-handoff).

## Email editor

**[Download the email skill (ZIP)](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip)** · [Install in your assistant](#install-the-skill) · [Connect to AttuneMail](#connect-your-assistant)

The skill draws on [15 product guides](plugins/attunemail/skills/attunemail-email-editor/SKILL.md#product-help). Once installed, try this prompt. **No key or email link needed.**

```text
$attunemail-email-editor
How do I test my welcome workflow
without sending an email?
```

> Open **Test workflow** on the saved workflow. Choose an event source and a test address, then select **Run without sending → View runs**. If a live workflow has pending edits, [test a separate inactive copy](https://www.attunemail.com/docs/automations#test).

### Edit a draft

[Connect your assistant](#connect-your-assistant) once, then open the email in AttuneMail.

- [**Campaigns → your draft → Message**](https://www.attunemail.com/docs/campaigns#edit-with-ai). If the campaign is paused, choose **Duplicate as draft** and check the copied audience.
- [**Workflows → your event workflow → Edit workflow**](https://www.attunemail.com/docs/automations#edit-workflow). Select the email step and choose **Edit email**.

1. Choose **Edit with your AI**. Select your connection and fill in **Your request**.
2. Choose **Copy prompt** and paste it into your assistant. It includes the skill name, request and email link. To write your own prompt in chat, use **Copy email link** and add your request.

| Example request | What happens |
| --- | --- |
| “What’s hard to read on a phone? Suggest two fixes.” | You get feedback in chat. Nothing is saved. |
| “Shorten the subject. Keep the offer and the deadline.” | Only the subject changes. The design stays intact. |
| “Make this a single column. Keep the copy, links and personalization.” | The body becomes HTML. Ask for advice if you need to keep editable blocks. |

The assistant verifies saved edits. Review the draft in AttuneMail. **Nothing is sent, scheduled or published.**

For a live workflow, **Update workflow** applies changes to new arrivals. People already enrolled keep their original sequence.

**Working without a connection?** Under **Edit with your AI → Instructions for your assistant**, choose **Copy instructions**. Share only the HTML you want reviewed. For a redesign, ask for the complete HTML, check it, then paste it back in **HTML** mode.

### Install the skill

Choose one method. Installing the skill grants no workspace access.

- **ChatGPT** — In an eligible workspace, open **Plugins → Skills → Add → Upload from your computer** and select the [ZIP](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip). [ChatGPT instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** — Open **Plugins → Add → Upload plugin** and select the [ZIP](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip). If you see **Customize**, open **Skills** there. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

<details>
<summary><strong>Codex and ChatGPT desktop</strong></summary>

Add AttuneMail’s [custom catalog](https://developers.openai.com/plugins/build/plugins) with the Codex CLI.

```sh
codex plugin marketplace add AttuneMailHQ/attunemail-skills
codex plugin add attunemail@attunemail-hq
```

Restart the desktop app to refresh the plugin list. Look for `attunemail:attunemail-email-editor`.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

Run this in a Claude Code session to install from our [custom marketplace](https://code.claude.com/docs/en/plugin-marketplaces).

```text
/plugin install attunemail --marketplace AttuneMailHQ/attunemail-skills
```

Start a request with `/attunemail:attunemail-email-editor`.

</details>

<details>
<summary><strong>Other compatible assistants</strong></summary>

Install the standalone skill with the Skills CLI.

```sh
npx skills add AttuneMailHQ/attunemail-skills --skill attunemail-email-editor
```

Select `attunemail-email-editor` in your assistant. [Read the skill instructions](plugins/attunemail/skills/attunemail-email-editor/SKILL.md)

</details>

### Connect your assistant

For linked drafts, use a Model Context Protocol (MCP) client that supports Streamable HTTP and API keys.

1. A workspace owner or admin opens **Settings → Connected accounts → API keys and AI agents → Manage API keys**. Choose **Edit email content** and select **Create live key**.
2. Add this server in the assistant’s MCP settings.

   ```text
   https://www.attunemail.com/v1/mcp
   ```

3. Store the key in the connection’s secure settings as a Bearer token or an `X-API-Key` header. **Never paste the key into chat.**
4. Check for `get_email` and `update_email`. Select the matching connection in **Edit with your AI**.

Your AI provider receives the linked email’s subject, HTML and design context. A link alone grants no access. Links last up to 24 hours. Choose **Disconnect link** to end access sooner.

<details>
<summary><strong>Troubleshooting links and recurring campaigns</strong></summary>

- **Missing tools** — Check the key permission and selected connection. If your client supports only OAuth, use the HTML option above.
- **Expired or disconnected link** — Reopen the draft and copy a fresh prompt with the same connection.
- **Campaign created by a recurring workflow** — Choose **Open campaign email** for that run. To change future campaigns, edit the workflow defaults.

[Connection guide](https://www.attunemail.com/docs/api-reference#edit-email) · [Email HTML rules](https://www.attunemail.com/docs/api-reference#email-html)

</details>

## AttuneMail support handoff

Turn redacted ticket notes into a four-line summary for a teammate. This separate skill keeps the result in chat. It never replies or changes a record.

```sh
npx skills add AttuneMailHQ/attunemail-skills --skill attunemail-support-handoff
```

**Try this fictional example without a connection.**

```text
Use attunemail-support-handoff with these notes only.
A customer asked how to export a report.
Support has an open task to send instructions by January 3 at 10:00 UTC.
The customer later said the export worked.
```

**What your teammate needs to know**

> **Request** — The ticket notes say the customer needed help exporting a report.<br>
> **Open work** — Support has a task to send instructions by January 3 at 10:00 UTC.<br>
> **Verify** — The customer reported success, but the task is still open.<br>
> **Next step** — Check whether the customer still needs instructions before replying.

For a live lookup, use a separate **Read** key on the [same MCP server](#connect-your-assistant). Enable only `find_customer` where possible. Provide one exact email address or saved customer ID in an approved workspace and chat. One lookup checks recent activity and open tasks.

[Support skill](skills/attunemail-support-handoff/SKILL.md) · [Support license](skills/attunemail-support-handoff/LICENSE.txt) · [Email skill](plugins/attunemail/skills/attunemail-email-editor/SKILL.md) · [Email skill license](plugins/attunemail/LICENSE) · [Getting started](https://www.attunemail.com/docs/getting-started)
