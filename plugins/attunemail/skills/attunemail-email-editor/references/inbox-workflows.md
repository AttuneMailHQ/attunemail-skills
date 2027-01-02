# Route incoming email with inbox rules

Create an inbound email workflow, preview which conversations match, and check assignments, delayed tasks and automatic replies.

[Open the current guide](https://www.attunemail.com/docs/inbox-workflows)

## Choose the forwarding inbox

[Help section](https://www.attunemail.com/docs/inbox-workflows#forwarding)

Open Workflows → Inbound email. You need permission to manage the inbox and edit workflows. Connect a forwarding address in Inbox if prompted. Confirm that the address shows Receiving mail and that a new message reaches the right queue.

Use an inbox workflow for a message arriving in that mailbox. For a signup, product action or subscription change, use a customer event workflow.

[Verify forwarding](https://www.attunemail.com/docs/shared-inbox-setup#outlook) — Check the rule, sender and destination before adding actions.

[Start from a customer event](https://www.attunemail.com/docs/automations#workflow) — Choose a different trigger for a product action.

## Match the right messages

[Help section](https://www.attunemail.com/docs/inbox-workflows#conditions)

Select New inbox workflow. Enter a Workflow name, choose the Inbox and set Run for. First email in a conversation is useful for routing a new request. Follow-up messages covers later replies. Every email can repeat an action as the conversation continues.

Open Filter by sender, content or contact. Match a Sender address or Sender domain, Subject contains, Message contains, Attachments, Contact or Lifecycle stage. For example, route new messages with “invoice” in the subject to the billing owner. Leave the sender filter empty if customers can write from different companies.

## Assign work and control automatic replies

[Help section](https://www.attunemail.com/docs/inbox-workflows#actions)

Use Assign conversation and select the new status. Use + Task to set a title and due time, + Tag to label the contact or + Note to leave team context. Enable a task reminder if the assignee needs to see it in Inbox until it is complete. Unassigned tasks go to the workflow owner. Check the separate task for messages that fail the conditions.

Open Delay, deals, automatic replies and more for Wait in minutes, a new deal or lead promotion. Delayed actions apply only to the latest unanswered message in an open conversation. The campaign pause option affects all pending regular campaigns for this sender and creates a review task.

Leave Automatic acknowledgement blank for internal routing. An acknowledgement uses the verified reply sender and counts against sending limits. At most one is sent per conversation.

## Test both outcomes without sending

[Help section](https://www.attunemail.com/docs/inbox-workflows#preview)

Choose Edit sample message. Set a fictional sender, subject and message that match the rule, then select Preview workflow. Check This workflow would run and verify the owner, task and delay. Change the subject so it falls outside the rule. Check The conditions did not match and any fallback task.

Preview creates no contact, task or email. Use Save draft to keep the rule inactive. Preview again after edits. Activate workflow applies to future messages. Activate with automatic replies can send to real customers, so confirm the reply sender and message first.

## Find a run or stop the rule

[Help section](https://www.attunemail.com/docs/inbox-workflows#history)

Open Recent activity and select Refresh activity. Match the run to the conversation and check the status and due time. For a waiting action, check for a newer reply or a resolved thread before treating it as a failure.

Use Disable to stop the rule while investigating. Saving changes to an active rule cancels waiting actions from its previous version. Review those conversations first. Delete removes an inactive workflow and its run history.

[Check the conversation](https://www.attunemail.com/docs/conversations#attention) — Verify the assignee, status and linked task.
