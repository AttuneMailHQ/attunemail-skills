# Connect a CRM or recover an import

Check CRM sync history, replay failed work, import companies and deals, and see which changes a migration rollback can undo.

[Open the current guide](https://www.attunemail.com/docs/crm-sync)

## Connect a CRM and check one record

[Help section](https://www.attunemail.com/docs/crm-sync#connect)

Go to Settings → Connected accounts → CRM connections. Choose Connect for a provider enabled in your workspace. Check the company account and the access requested. If the provider is missing, use the CSV migration steps below.

Return to the connection and inspect Last successful sync, Failures and Updates. Select Sync now when available. Compare one customer you recognize with the source record. Check the email, company link, owner and marketing permission individually before using the record in an audience.

If your workspace receives notifications and uses manual sync, check both the notification status and the latest successful job. A connected account alone cannot tell you which fields changed.

## Investigate a failed sync

[Help section](https://www.attunemail.com/docs/crm-sync#history)

Open History on the affected connection. In Sync job history, match the start time and job kind to the change you expected. Review the status, record counts and conflicts. Check whether a newer job already applied the change.

Correct the account access or conflicting data first. Use Replay on the affected job when available. Compare the new status with the source record before retrying. Pause a connection while investigating repeated changes. Use Resume when the cause is resolved.

Disconnect stops further sync and any configured updates back to that CRM. Check which workflows rely on the data before disconnecting. To undo a migration import, use the import’s own recovery controls.

## Migrate contacts, companies and deals with CSV files

[Help section](https://www.attunemail.com/docs/crm-sync#migration)

Open Settings → Customer data → Import & migration. Under Switch tools, select your previous service. Export its audiences and suppression history. Bring in blocked addresses before enabling any campaign. Keep an untouched copy of every export.

For Companies, deals, and relationships, match the headers shown for each file. Use email and company to connect a contact to its company. For a deal, check name, company and contact_emails. Review an example with two contacts on the same deal.

Only confirm documented marketing permission when you have evidence for everyone it covers. Select Queue relationship data once. Imports continue in the background. Compare a company, a linked deal and a blocked address with the originals before importing another batch.

[Import people and review fields](https://www.attunemail.com/docs/accounts#add-import) — Map contact columns and download the review.

[Compare source types](https://www.attunemail.com/docs/integrations#choose-connection) — Choose between an export, a connected CRM and an event source.

## Retry, finish or undo an import

[Help section](https://www.attunemail.com/docs/crm-sync#recovery)

In Import history and recovery, choose Refresh. Find the job by name and progress, then download Result. Compare the created, updated, invalid, skipped and blocked counts. Keep this report if you need to explain later changes.

For a failed job, use Retry after fixing the cause. If all rows were already saved, Finish import completes the remaining work. Check the result before uploading the same file again.

Rollback is available for a completed or failed migration job. It removes links created by the migration and unused records, restores unchanged records and preserves suppression history. Later edits and records in use can remain. Review the affected records with their owners before proceeding. Afterward check a linked company, an edited contact and a suppressed address.

## Switch services without sending twice

[Help section](https://www.attunemail.com/docs/crm-sync#cutover)

Review the Cutover checklist. Check saved templates, forms, audiences, exclusions and event mappings. Compare a controlled contact in both systems and confirm that the new trigger runs only once. Keep the replacement schedule paused until you know who will stop the old one.

Record outstanding work, including scheduled campaigns and waiting workflow steps in the previous service. Confirm that old recurring sends are stopped and the replacement is ready before choosing Mark migration complete. Check the first run and reconcile the audience counts.

[Check an event before cutover](https://www.attunemail.com/docs/testing-events#safe-testing) — Separate a test event from a live delivery.
