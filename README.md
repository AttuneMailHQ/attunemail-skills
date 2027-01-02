<img align="right" src="plugins/attunemail/assets/icon.png" width="42" height="42" alt="">

# AttuneMail for AI assistants

[AttuneMail](https://www.attunemail.com) brings customer profiles, email campaigns, automated workflows, sales and support into one workspace. Use your AI assistant to learn the product and get help with everyday tasks.

**[Download the AttuneMail skill (ZIP)](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip)** · [Install](#install-the-skill) · [Product guides](plugins/attunemail/skills/attunemail-email-editor/SKILL.md#product-help)

- **Product knowledge** — 21 guides covering contacts, campaigns, workflows, inbox, CRM, integrations, billing and troubleshooting.
- **[Migration planning](#plan-a-migration)** — Trace when your current system sends or skips an email and see which rules can move to AttuneMail.
- **[Email editing](#email-editor)** — Review a design or update one campaign or workflow draft. You stay in control of sending and publishing.
- **[Support handoffs](#attunemail-support-handoff)** — Give a teammate a short summary of a customer’s request, open tasks and next step.

## Try a task before connecting

[Explore four examples](https://www.attunemail.com/solutions#try-trial) with fictional data. Ask your assistant what happens when a customer pays before a reminder or when attendance is unknown. You can compare the decision with the guide before signing up. These examples leave your workspace unchanged.

## Ask about AttuneMail

[Install the skill](#install-the-skill) and ask in your own words. **No API key or workspace connection is needed for product help.**

| Topic | Try asking |
| --- | --- |
| [Contacts](https://www.attunemail.com/docs/accounts#permission) | How do I import a CSV and respect earlier opt-outs? |
| [Campaigns](https://www.attunemail.com/docs/campaigns#subject-test) | How do I compare two subject lines? |
| [Workflows](https://www.attunemail.com/docs/automations#test) | How do I test my welcome sequence without sending email? |
| [Inbox](https://www.attunemail.com/docs/conversations#team-inbox) | Who gets new conversations when the duty owner is away? |
| [CRM](https://www.attunemail.com/docs/deals-tasks#next-step) | How do I assign a follow-up on a deal? |
| [Integrations](https://www.attunemail.com/docs/integrations#stripe) | How do I connect Stripe billing events? |
| [Billing](https://www.attunemail.com/docs/settings#usage-billing) | Where can I check my remaining email allowance? |
| [Troubleshooting](https://www.attunemail.com/docs/testing-events#enrollment-failures) | Why didn’t someone enter my workflow? |

The assistant gives you steps and a link to the relevant guide. It can point you to **Settings → Plan & billing**, for example. Your live balance stays private.

### How answers stay current

With browsing enabled, the skill checks the relevant public guide before answering, planning a migration or editing an email. It keeps private data out of documentation requests.

**Documentation updates don’t require a reinstall.** If browsing is unavailable, the skill uses the bundled guides. Update the plugin or download a new ZIP to refresh the instructions and offline guides.

The plugin and ZIP use the same [skill instructions](plugins/attunemail/skills/attunemail-email-editor/SKILL.md) in this public GitHub repository.

## Install the skill

Choose one method. The same skill handles product help, migration planning and email editing. It appears as `attunemail-email-editor`. Installation grants no workspace access.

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

Select `attunemail-email-editor` in your assistant. [Read the instructions](plugins/attunemail/skills/attunemail-email-editor/SKILL.md)

</details>

## Plan a migration

Use the [AttuneMail AI skill](https://www.attunemail.com/skills) in your assistant to plan a move from another provider or from email logic in your own application. No AttuneMail API key or code upload to AttuneMail is needed.

**Moving from a provider**

> Review our welcome sequence using the Mailchimp settings you can read and these redacted exports. Which contacts can we import, which rules need rebuilding and how do we avoid sending twice to people already in the sequence?

**Moving from a SaaS or on-premises application**

> Trace trial reminders from the scheduled job to the final database check. Show which waits and decisions can move to AttuneMail, what events our app still needs to send and how to test an upgrade just before the reminder.

Choose the repository, files or connected account your assistant may read. Redacted screenshots and descriptions also work. Leave out credentials and personal data. A contact list alone can’t tell the assistant when a sequence stops.

The proposal identifies the source of each rule, recommends a first workflow and highlights any gaps. It covers opt-outs, examples for missing events, send and skip tests, and a switch that accounts for queued messages. The review leaves your code, provider and AttuneMail workspace unchanged.

## Email editor

[Download the skill (ZIP)](https://raw.githubusercontent.com/AttuneMailHQ/attunemail-skills/main/downloads/attunemail-email-editor.zip) · [Install the skill](#install-the-skill) · [Connect your assistant](#connect-your-assistant)

### Edit a draft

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

**Without a connection**, open **Instructions for your assistant → Copy instructions** in the same dialog. Share only the HTML you choose. Review the returned HTML before pasting it back.

### Connect your assistant

To work by link, use a Model Context Protocol (MCP) client that supports Streamable HTTP and API keys.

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

<details>
<summary><strong>Try a fictional handoff without a connection</strong></summary>

```text
Use attunemail-support-handoff with these notes only.
A customer asked how to export a report.
Support has an open task to send instructions by January 3 at 10:00 UTC.
The customer later said the export worked.
```

**Example handoff**

> **Request** — The ticket notes say the customer needed help exporting a report.<br>
> **Open work** — Support has a task to send instructions by January 3 at 10:00 UTC.<br>
> **Verify** — The customer reported success, but the task is still open.<br>
> **Next step** — Check whether the customer still needs instructions before replying.

</details>

For a live lookup, use a separate **Read** key on the [same MCP server](#connect-your-assistant). Enable only `find_customer` where possible. Provide one exact email address or saved customer ID in an approved workspace and chat. One lookup checks recent activity and open tasks.

[Support skill](skills/attunemail-support-handoff/SKILL.md) · [Support license](skills/attunemail-support-handoff/LICENSE.txt) · [AttuneMail skill](plugins/attunemail/skills/attunemail-email-editor/SKILL.md) · [Email skill license](plugins/attunemail/LICENSE) · [Getting started](https://www.attunemail.com/docs/getting-started)

<details>
<summary><strong>Maintainers · Build and check the ZIP</strong></summary>

Edit [the skill and offline guides](plugins/attunemail/skills/attunemail-email-editor/SKILL.md#product-help) here. Rebuild the ZIP and include it in the same change. The check verifies each guide’s public URL and compares the files inside the ZIP to the plugin sources.

```sh
python3 scripts/package_skill.py
python3 scripts/package_skill.py --check
```

</details>
