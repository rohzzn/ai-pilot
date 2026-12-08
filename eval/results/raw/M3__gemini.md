I cannot access your upcoming calendar events, emails, chats, or files right now because no workspace data connectors are currently enabled in your Gemini Enterprise workspace.

📌 Recommended Action: If you need to prepare for your meeting right away, paste the meeting invite (attendees and agenda) or upload relevant files here, and I will immediately build your meeting brief, key questions, and reading priorities. To enable automatic meeting prep going forward, ask your IT or Gemini Enterprise administrator to connect your workspace tools.

⚡ Option 1: Prepare Right Now (No Setup Needed)

You can share the raw context directly in this chat, and I will synthesize it into an executive prep sheet:

What to Share	How I Will Help
Meeting invite or agenda	Extract goals, key decision points, and suggested questions for attendees.
Recent emails or chat threads	Summarize open action items, unresolved issues, and tone/context.
Attached or pasted documents	Highlight the top sections to read first and flag critical numbers or risks.

🔌 Option 2: Enable Workspace Connectors (Automatic Prep)

Gemini Enterprise supports native connectors for both Microsoft 365 and Google Workspace, allowing me to search across your calendar, email, chat, and files automatically.

Workspace Suite	Supported Services	Key Setup Note
Microsoft 365	Outlook (Mail & Calendar), Teams, OneDrive, SharePoint	A single Microsoft 365 connector covers all surfaces via Microsoft Graph API using either Google-managed OAuth or your organization's Microsoft Entra app.
Google Workspace	Google Calendar, Gmail, Google Chat, Google Drive	Uses Google-managed OAuth connectors, so admins no longer need to create custom OAuth clients.

🛠️ High-Level Admin Setup Steps

If you or your IT administrator have access to the Google Cloud console, connectors are configured as follows:

Step	Action
1. Verify Permissions	Ensure the admin has the Discovery Engine Editor role (roles/discoveryengine.editor) in Google Cloud IAM.
2. Create Data Store	In the Google Cloud console, navigate to Gemini Enterprise > Data stores > Create data store and select your source (e.g., Microsoft 365 or Google Calendar/Gmail/Drive/Chat).
3. Configure Auth & Actions	Complete OAuth setup and enable the specific read actions you want (for Microsoft 365, read actions beyond profile lookup must be explicitly selected).
4. Connect & Authorize	Attach the data store to your Gemini Enterprise app; once active, authorize your account when prompted to start querying your data.

⚠️ Watch out for: For Microsoft 365, mailboxes must be hosted in Exchange Online (on-premises hybrid mailboxes are not accessible via Microsoft Graph), and some permissions require Microsoft Entra admin consent.

Would you like to paste your meeting details here so I can start prepping your brief right now?