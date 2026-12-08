I can't draft this from your schedule yet because no calendar connector is currently enabled in your Gemini Enterprise workspace, so I don't have access to your events for this week.

📌 Recommended Next Step

If you want this message ready right away, paste or list your top calendar items for this week (e.g., meeting titles, days/times, and any key context) in your next reply. I will immediately turn them into a concise, ready-to-paste Teams update for your team—without sending anything.

⚙️ How to Connect Your Calendar for Future Requests

To let Gemini Enterprise read your calendar automatically going forward, your workspace administrator can connect Microsoft 365 (recommended, as one connector covers Outlook calendars, mail, Teams, SharePoint, and OneDrive) or a standalone Microsoft Outlook data store.

Step	Action Required	Key Details
1. Choose Connector	Select Microsoft 365 or Microsoft Outlook in Google Cloud console (Gemini Enterprise > Data stores > Create data store)	Microsoft 365 is a single connector for Outlook calendars and Teams via the Microsoft Graph API.
2. Configure Auth	Set up OAuth 2.0 authentication	Use Google-managed OAuth (default for Microsoft 365 commercial/GCC tenants) or register a Microsoft Entra ID app and provide your Client ID, Client secret, and Tenant ID.
3. Enable Calendar Permissions	Grant Calendars.Read and enable calendar actions	For Microsoft 365, read-only actions like List calendar events are not enabled by default and must be explicitly selected.
4. Attach & Authorize	Connect the data store to your Gemini Enterprise app and sign in	Once the data store state is Active, authorize your account to start querying calendar events.

⚠️ Watch out for: Your mailbox must be hosted in Exchange Online—mailboxes hosted on-premises in a hybrid Exchange setup are not accessible via the Microsoft Graph API and will return errors.

💬 Ready to Draft?

Share your top 3 events for this week (Nov 23–29, 2026) and let me know if you prefer a casual or formal tone for your team, and I'll put the Teams draft together right away.