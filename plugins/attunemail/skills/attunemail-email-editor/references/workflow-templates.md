# Set up a workflow from a template

Choose an email workflow template, check when trial reminders stop, or set up recurring campaigns and follow-up tasks with review controls.

[Open the current guide](https://www.attunemail.com/docs/workflow-templates)

## Choose a template by its start and stop events

[Help section](https://www.attunemail.com/docs/workflow-templates#choose)

Open Workflows → Create workflow → Start from a template. Compare Starts on, Steps and Stops on with the events your app actually sends. Selecting a template opens the editor. Review the sequence and save a draft before activation.

Welcome new customers starts on customer.signed_up and checks for customer.activated. Guide product activation starts on onboarding.started and looks for onboarding.completed. Choose the one whose goal matches what a successful customer does.

Use Start from scratch for a different customer event, a recurring campaign or a sales signal. If you only need the same look for multiple emails, save an email template instead.

[Reuse a message design](https://www.attunemail.com/docs/email-editor#templates) — Save the design separately from the trigger and wait steps.

## Check that trial reminders stop after an upgrade

[Help section](https://www.attunemail.com/docs/workflow-templates#trial)

Select Support a product trial. The starter uses trial.started, waits three days after the first message and checks for subscription.started. Compare both names with the events received for a single test customer. If your billing system records upgrades under another name, change the goal to match the event you actually receive.

Save an inactive draft. In Test workflow, select an event source and use an existing test contact you control. The test respects recorded permission. Select Run without sending. Check a trial with no upgrade and one where the same person upgrades during the wait. Open each run after the wait. Verify that the upgraded customer exits before the follow-up. A dry run leaves waits on their schedule.

An upgrade goal alone does not handle a cancellation. Add a separate exclusion for cancelled trials and check a third run before enabling delivery.

If the reminder still appears, compare the resolved customer and event time with the recorded decision. An upgrade received after that decision cannot undo an email already sent.

[Compare three trial outcomes](https://www.attunemail.com/solutions#try-trial) — Try the decision with fictional records before connecting an event source.

[Test the saved workflow](https://www.attunemail.com/docs/automations#test) — Check a run before enabling sends.

[See a trial activation example](https://www.attunemail.com/solutions/trial-activation) — Plan the customer milestone and the follow-up timing.

## Prepare a campaign on a schedule or customer date

[Help section](https://www.attunemail.com/docs/workflow-templates#recurring)

Under Start from scratch, choose A schedule or audience change. Name the workflow. Under When should it run? choose Recurring schedule, A date in customer details or When the audience is refreshed.

Set Evaluation frequency where offered. For a renewal reminder, choose the Customer date field and set the number of days before or after the date. Check a customer with a known renewal date and one with a missing date before enabling the workflow.

Choose the eligible audience and add any conditions. In Limits and review, set Maximum recipients per run and Minimum days between including the same person. A weekly check can include the same customer again if your limits allow it.

## Decide what a campaign run can do

[Help section](https://www.attunemail.com/docs/workflow-templates#approval)

In Campaign action, choose the email approach. Choose Create a draft for review for the first run. Prepare draft and recipient previews adds recipient-specific work. Inspect the campaign from Runs before increasing the automation level.

Deliver approved clean email can send real messages. Check the verified sender, eligibility, limits and review requirements. Only choose Approve reviewed workflow after checking the version you want to run. Save and confirm the active state separately. Treat Run workflow as a real run.

[Inspect the prepared campaign](https://www.attunemail.com/docs/automations#prepared-campaign) — Find the exact campaign produced by an earlier run.

## Prepare a follow-up for an inactive deal

[Help section](https://www.attunemail.com/docs/workflow-templates#sales)

Choose A follow-up signal. Under Customer signal, choose An inactive open deal. Set Days without deal activity and Minimum deal value. Other options include a high-intent enquiry, a trial awaiting activation or a customer event. Choose a trigger before saving. A different trigger type needs a new workflow.

Under Review and limits, set Preparation mode. Start with Require review and approval. Open Customers → Follow-ups to inspect the proposed task and draft. The active deal owner is preferred, then the contact owner, then the approving teammate. A campaign draft requires recorded marketing permission.

Automatic preparation after an approved run requires a completed approved manual run of that version. Check the daily maximum, holdout percentage and measured goal. Preparing the task and draft leaves sending for a separate campaign decision.

[Review a suggestion](https://www.attunemail.com/docs/deals-tasks#review-recommendation) — Compare the signal with customer activity before approving it.

[Trace a prepared task](https://www.attunemail.com/docs/automations#sales-runs) — Check the decision recorded for that run.
