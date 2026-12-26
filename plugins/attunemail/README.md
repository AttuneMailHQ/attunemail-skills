# AttuneMail for Codex and Claude Code

Get step-by-step AttuneMail help, review a design or change one campaign or workflow draft.

[Install the plugin](https://github.com/AttuneMailHQ/attunemail-skills#install-the-skill) · [Connect your assistant](https://github.com/AttuneMailHQ/attunemail-skills#connect-your-assistant) · [Read the skill](skills/attunemail-email-editor/SKILL.md)

## Ask a question

Select `attunemail:attunemail-email-editor` in Codex or start with `/attunemail:attunemail-email-editor` in Claude Code.

> How can I import people from a CSV and respect existing opt-outs?

The skill uses [15 product guides](skills/attunemail-email-editor/SKILL.md#product-help) and links to the relevant steps. It can answer general questions without reading your workspace.

## Edit one email

For linked drafts, [connect AttuneMail](https://www.attunemail.com/docs/api-reference#edit-email) over Streamable HTTP at `https://www.attunemail.com/v1/mcp`. Store a dedicated **Edit email content** key in your assistant’s secure settings. Keep it out of chat. Check that `get_email` and `update_email` are available.

- **Campaigns → your draft → Message**. For a paused campaign, choose **Duplicate as draft** first.
- **Workflows → your event workflow → Edit workflow**. Select the email step and choose **Edit email**.

Choose **Edit with your AI**, select the connection and describe your request. Select **Copy prompt** and paste it into the assistant. Or choose **Copy email link** and add your request in chat.

**Ask for feedback** to get suggestions in chat without saving.

> Which part of this design is hardest to read on mobile? Suggest two fixes.

**Ask for an edit** to save and verify the linked draft. A subject change preserves the design. Replacing the body switches it to HTML.

> Shorten the subject and keep the deadline. Leave the rest of the email alone.

Review saved edits in AttuneMail. The skill never sends, schedules or publishes. For a live workflow, changes stay in the draft until **Update workflow**. People already enrolled keep their original sequence.

Without a connection, choose **Copy instructions** and supply the HTML you want to share. You can review the returned HTML and paste it back yourself.
