# AttuneMail for Codex and Claude Code

Ask about contacts, campaigns, workflows, inbox, CRM, integrations and billing. You can also plan a migration, review a design or edit one campaign or workflow draft.

[Install AttuneMail](https://github.com/AttuneMailHQ/attunemail-skills#install-the-skill) · [Explore 21 product guides](skills/attunemail-email-editor/SKILL.md#product-help) · [Connect your assistant](https://github.com/AttuneMailHQ/attunemail-skills#connect-your-assistant)

## Try a task before connecting

[Explore four examples](https://www.attunemail.com/solutions#try-trial) with fictional data. Ask your assistant what happens when a customer pays before a reminder or when attendance is unknown. You can compare the decision with the guide before signing up. These examples leave your workspace unchanged.

## Ask about AttuneMail

Select `attunemail:attunemail-email-editor` in Codex or start with `/attunemail:attunemail-email-editor` in Claude Code. Ask a question in your own words.

- How do I import contacts while respecting earlier opt-outs?
- Where do I assign incoming conversations to my team?
- How can I see why someone didn’t enter my workflow?
- What should I check if a deal is missing from a report?

No workspace connection is needed for product help. When browsing is available, the skill checks the relevant public docs first and links to the steps. If browsing is unavailable, it uses the packaged guides. Update the plugin to refresh offline copies and get changes to the skill itself.

## Plan a migration

Tell the assistant which code or connected provider settings it may read. You can also supply redacted exports, screenshots or a description. Keep secrets and personal data out of the request. No AttuneMail key or upload to AttuneMail is needed.

> Review our provider’s welcome sequence and the reminder job in our app. What can we move to AttuneMail? Show me where the rules come from, what events we need and how to test opt-outs, upgrades and messages already queued.

The assistant proposes a first workflow, maps send and skip rules and flags missing evidence. The assessment leaves your code, settings and emails unchanged. [See migration examples](https://github.com/AttuneMailHQ/attunemail-skills#plan-a-migration).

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
