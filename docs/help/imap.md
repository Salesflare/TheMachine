---
title: Other email (IMAP)
area: connections
summary: Mail from any provider with IMAP, like iCloud, Yahoo, Fastmail, Telenet or your own domain.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
---
## What it reads

Your inbox and your Sent folder: the last 7 days when you connect, then everything new. New mail reaches your Machine within seconds when your provider supports it (most do), else within 5 minutes. Mail you send counts too, so it learns how you write and what you promised. Other folders aren't read.

Nothing is changed in your mailbox, apart from a copy of what The Machine sends, in your Sent folder. Mail isn't marked read.

It keeps the text of PDF, Word, Excel and PowerPoint files attached to your email too, as knowledge, never a to-do. See [Files in your email](gmail.md#files-in-your-email).

## What it can do

It sends email only with your approval, through your provider's mail server (SMTP) with the same password. A copy goes in your Sent folder. Replies keep their thread, and your signature is the one from Settings, else the one your sent mail ends with.

A Gmail emoji reaction can show on its email. IMAP can’t send email reactions.

## Connect it

1. In the dashboard, open **Connections**, then **Email**, and pick **Other email**.
2. Fill in your email address and password.
3. Press **Connect**.

Many providers want an app password for mail apps, not your normal password. Make one in your provider's account settings:

- iCloud: an app-specific password at account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: your normal Telenet mail password.
- Zoho Mail with two-factor authentication: an application-specific password in your Zoho account, Security.
- Proton Mail: run Proton Mail Bridge on the same computer and use the password Bridge shows. It works only with The Machine on that same computer. The Machine shows the fingerprint of Bridge’s certificate and trusts only that one.

The server settings are filled in for most providers. Yours not found? Open **Server settings** and type what your provider gives for mail apps: the IMAP and SMTP servers, their ports and security (SSL/TLS or STARTTLS). The Machine never connects without TLS.

Gmail or Microsoft mail, also on your own domain? Pick **Gmail** or **Outlook** instead. They sign in without a password. Their servers typed in Server settings go there too: Microsoft no longer takes passwords from mail apps.

Typed an address on Microsoft 365? The form says so and shows **Sign in with Microsoft** in place of the password. It opens the Outlook sign-in. Not found in a few seconds? The password form stays.

## When it stops

- **The mail server refused the password**: you changed it, or the app password was removed. Connect it again with the new one.
- **The mail server refused the password for sending**: nothing was sent. Connect it again; if it keeps refusing, check the SMTP server in Server settings. Until then it only reads.
- A send that failed names an address: your mail server refused it, so nothing was sent, to anyone. Correct or remove that address, then send it again.
- **The mail server isn’t taking it right now**: it tried for an hour and nothing was sent. Tap **Send again** later.
- **Couldn’t reach the mail server**: it retries by itself. If it keeps failing, check the server name in Server settings.
- **The mail server’s certificate is for** another name: shared hosting often answers with its own server name. Type the name shown in Server settings. The Machine never skips the certificate check.

## Remove it

**Connections**, open the account, **Details**, then **Disconnect**. It stops reading and what it already brought in stays. Remove the app password at your provider too.
