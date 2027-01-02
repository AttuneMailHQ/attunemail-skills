# Connect a shared inbox

Set up a team mailbox with Gmail, Zoho Mail or Outlook forwarding. Verify incoming mail, choose a reply sender and troubleshoot missing messages.

[Open the current guide](https://www.attunemail.com/docs/shared-inbox-setup)

## Choose how the team will receive mail

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#connection)

Open Inbox → Mailbox settings or Settings → Connected accounts → Mailboxes. Check that you have permission to manage the inbox. If you see Read only, ask a workspace owner or admin to make the connection.

For team support, connect a dedicated address that everyone with inbox access is allowed to read. A mailbox used only to match existing customer conversations will not create a shared support queue. Use forwarding if you want to route selected new messages.

## Connect Gmail as a support inbox

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#gmail)

On the Gmail card, select Use as a shared support inbox. Enter the team address, then connect and sign in directly to that mailbox. The addresses must match. Personal messages in the account are also shared, so check the account before approving access.

Return to Mailbox sync health. Check the address and Support inbox label. In Inbox, choose All and filter to that mailbox. If Microsoft 365 offers a direct connection in your workspace, use the same shared setting. If it offers Set up Outlook forwarding, follow the redirect steps below.

## Connect a Zoho Mail address or alias

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#zoho)

Under Zoho Mail, enter the Support email address. Use the mailbox you own or a confirmed alias. Connect with the account that controls that address. Zoho uses the support address directly.

If the address conflicts, compare it with the address already saved for the connection. If the data center is unavailable, confirm the account’s region and check which data centers the connection supports. Ask support if your region needs setup.

If you enable Check reply headers before follow-ups, review any warning about missing headers. Use Repair missing reply headers where offered and check the affected conversations again before relying on a reply check.

## Route Outlook mail with a redirect rule

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#outlook)

Choose Set up Outlook forwarding or Inbox → Add inbox → Forward email to Inbox. Enter the Mailbox address, select Send verification and enter the code from that inbox. Choose Verify address. Keep the Private forwarding address within your team.

In Outlook, add a rule for the messages you want to share. Choose Redirect to and use the private address. Forward to can change the sender that AttuneMail sees. If your organization blocks redirection, check with the mailbox administrator. For other providers, complete any Provider confirmation shown during setup.

From another address, send a new message to the team mailbox with the exact test subject shown in AttuneMail. Keep the team address in To or Cc. Select Check forwarding and look for Receiving mail. If setup stays pending, use the reason shown to fix the rule and send a fresh test. Attachments stay in the original mailbox.

## Check who will appear on replies

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#replies)

Open the forwarding connection. Leave Receive only selected until the intended sender is verified. Under Send replies from, choose the sender, read the customer-facing address and reply destination, then choose Save reply sender.

If forwarding breaks sender checks, Enable signed copies provides a Contact link that addresses one message to both destinations. Review any open drafts before replying. Before turning signed copies off, update links you have shared. Retire addresses stops the previous verification addresses from working. Mailbox forwarding continues.

[Verify a sender](https://www.attunemail.com/docs/sending-domains#verify-sender) — Check the address and domain you want to reply from.

## When a forwarded sender cannot be confirmed

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#confirm-sender)

If a conversation says We couldn’t verify the forwarded copy, leave the reply on hold. Check the original in the team mailbox. Ask a workspace administrator to verify the sender. AttuneMail has not contacted the customer about the warning.

As a last resort, an administrator can open Other verification options and choose Create confirmation address. It works for one message for 30 minutes. Creating the address sends no email. Contact the sender through a trusted channel. Ask them to send a new email from the same account to that address with the exact original subject and text, without attachments.

Choose Check confirmation. If the address expired, Replace address cancels the old one. Wait until the sender is confirmed before replying.

## Find a missing message or failed sync

[Help section](https://www.attunemail.com/docs/shared-inbox-setup#sync)

Check Last success, Saved, Matched, Ignored and Failures in Mailbox sync health. For a connected provider, open History and inspect the failed job. Correct access first. Use Resume on a paused connection, Sync now for a fresh check or Replay on an eligible failed job. Check the result before trying again.

Forwarding only brings in new messages that match the rule. Check Last received and the original mailbox. In Inbox, reset the queue and mailbox filters. Pause temporarily stops the connection. Before using Disconnect, check which teammates and inbox workflows depend on it.

[Assign conversations](https://www.attunemail.com/docs/conversations#team-inbox) — Set a duty owner and first response goal.

[Route incoming mail](https://www.attunemail.com/docs/inbox-workflows#conditions) — Use a condition to assign only matching conversations.
