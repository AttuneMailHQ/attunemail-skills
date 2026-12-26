# AttuneMail

Ask how to use AttuneMail, get feedback on a design or edit a campaign or workflow email. The `attunemail-email-editor` skill includes 15 [product guides](skills/attunemail-email-editor/references/automations.md). Installation gives the assistant no access to your workspace.

### Ask for help

No key or email link is needed for general questions. Try either of these.

> $attunemail-email-editor How do I import a CSV without mailing anyone who opted out?

> $attunemail-email-editor How can I test a welcome workflow without delivering email?

The assistant can explain where to go, what to check and how to resolve common problems. It cannot see your workspace, usage or delivery history from these guides.

Install from the AttuneMail catalog in Claude Code.

```text
/plugin install attunemail --marketplace AttuneMailHQ/attunemail-skills
```

## Set up the connection

Use a compatible MCP client with the [AttuneMail endpoint](https://www.attunemail.com/docs/api-reference) at `https://www.attunemail.com/v1/mcp`. Save a dedicated API key with **Edit email content** permission in the client's connection settings. Keep the key out of chat. The skill uses only `get_email` and `update_email`.

## Edit one email

The standalone skill is named `attunemail-email-editor`. In Codex and Claude Code, the plugin lists it as `attunemail:attunemail-email-editor`. If your assistant asks you to choose a skill, select the name that matches your installation. In Claude Code you can start with `/attunemail:attunemail-email-editor`.

1. In a campaign draft, open **Message**. For a paused campaign, choose **Duplicate as draft** first. For a workflow, choose **Edit workflow**, select the step and choose **Edit email**.
2. Select **Edit with your AI**, choose your connection, describe the request and choose **Copy prompt**. Paste it into the connected assistant. You can also choose **Copy email link** and type your own request.
3. Ask for feedback to get suggestions without saving. Ask for a change to save the draft and verify the result. A subject edit keeps the design. A changed body becomes HTML. Review your draft in AttuneMail. Only **Update workflow** applies changes to new arrivals. The skill never sends, schedules or publishes.

Without a connection, provide the HTML you want to share and ask for revised HTML to review. The assistant cannot save those changes for you.

[Download and installation options](https://github.com/AttuneMailHQ/attunemail-skills#email-editor)
