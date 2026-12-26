# AttuneMail Email Editor

Edit one campaign or workflow email draft with your assistant. The plugin includes the `attunemail-email-editor` skill. It contains no executable scripts and does not connect to your workspace on installation.

Install from the AttuneMail catalog in Claude Code.

```text
/plugin install attunemail --marketplace AttuneMailHQ/attunemail-skills
```

## Set up the connection

Use a compatible MCP client with the [AttuneMail endpoint](https://www.attunemail.com/docs/api-reference) at `https://www.attunemail.com/v1/mcp`. Save a dedicated API key with **Edit email content** permission in the client's connection settings. Keep the key out of chat. The skill uses only `get_email` and `update_email`.

## Edit one email

The standalone skill is named `attunemail-email-editor`. In Codex and Claude Code, the plugin lists it as `attunemail:attunemail-email-editor`. If your assistant asks you to choose a skill, select the name that matches your installation. In Claude Code you can start with `/attunemail:attunemail-email-editor`.

1. Open **Message** in a campaign draft or open an email in the workflow editor. Select **Edit with your AI → Copy email link**.
2. Paste the link and describe the change. For example, ask the assistant to shorten the opening and preserve the call to action.
3. Ask the assistant to save and verify the draft. Review it in AttuneMail. Only **Update workflow** applies workflow changes. This skill never sends, schedules or publishes.

Without a connection, provide the HTML you want to share and ask for revised HTML to review. The assistant cannot save those changes for you.

[Download and installation options](https://github.com/AttuneMailHQ/attunemail-skills#email-editor)
