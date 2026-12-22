# AttuneMail support handoff

Prepare a private, four-line handoff for the teammate taking over a support conversation. Start with a redacted ticket note. For live context, the skill can use one read-only AttuneMail customer lookup. It never sends email, saves a draft or changes a task.

## Install

```sh
npx skills add AttuneMailHQ/attunemail-skills --skill attunemail-support-handoff
```

## Try it with a fictional ticket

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

## Connect AttuneMail for live lookups

1. In AttuneMail, open **Settings → Connected accounts → API keys and AI agents → Manage API keys**. A workspace owner or admin can create a dedicated live key with **Read** permission.
2. Connect an MCP client to `https://www.attunemail.com/v1/mcp` using Streamable HTTP. Store the key in the client's credential store and configure the `X-API-Key` header there. Keep keys out of chat and source control.
3. If the client supports tool restrictions, enable only `find_customer`. Ask for a handoff using one exact email address or a saved AttuneMail customer ID in the intended workspace.

The lookup includes recent activity and open tasks. The skill flags missing information and keeps the handoff in the current chat. Use a workspace and chat approved for the customer data involved.

[Read the skill](skills/attunemail-support-handoff/SKILL.md) · [View the license](skills/attunemail-support-handoff/LICENSE.txt) · [AttuneMail API and MCP setup](https://www.attunemail.com/docs/api-reference)
