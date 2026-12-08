I can't access your email right now because no email connector (such as Microsoft Outlook, Microsoft 365, or Gmail) is currently connected to your Gemini Enterprise workspace.

Recommended Action: Ask your workspace administrator to enable an email data store in Gemini Enterprise, or paste/upload the email threads you want reviewed directly into this chat so I can prioritize them and extract deadlines for you right away.

🔗 How to Connect Your Email to Gemini Enterprise

Your Google Cloud or IT administrator needs to set up an email connector in the Google Cloud console before Gemini Enterprise can read your inbox.

Option	Best For	Key Setup Steps
Microsoft 365 Connector	Organizations using Outlook alongside Teams, OneDrive, and SharePoint	Create a single Microsoft 365 data store in the Google Cloud console (using Google-managed OAuth or your own Microsoft Entra app) and explicitly enable Outlook read actions such as Search email and List messages in a folder.
Microsoft Outlook Connector	Connecting only Outlook mail, calendar, and contacts	Register an OAuth 2.0 app in Microsoft Entra ID, grant Mail.Read API permissions, create the Microsoft Outlook data store in Gemini Enterprise (Data stores > Create data store), and connect it to your app.
Gmail Connector	Organizations using Google Workspace	Set up a Gmail data store and configure OAuth for Gmail in the Gemini Enterprise section of the Google Cloud console.

⚠️ Watch out for: If your organization uses Microsoft Outlook, your mailbox must be hosted in Exchange Online—on-premises or hybrid Exchange mailboxes without REST API access cannot be queried by the connector.

⚡ Want Help Right Now?

If you need a quick triage before your connector is set up, you can copy and paste the text of your recent email threads (or upload an exported file) directly into our chat. I will immediately rank the top 5 threads, list the exact action needed from you, and flag every deadline.