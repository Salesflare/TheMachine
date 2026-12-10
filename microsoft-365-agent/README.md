# The Machine for Microsoft 365 Copilot

A declarative agent for Microsoft 365 Copilot, listed in Microsoft's Agent Store. Its one action is the official
MCP address, `https://mcp.themachine.computer/mcp`, the same server the ChatGPT app and the Claude connector use
(docs/ai-connections.md). The person signs in to their The Machine account the first time Copilot calls it; their
Machine's consent page still decides what Copilot may do.

`package/` holds the app package's files:

- `manifest.json`: the Microsoft 365 app manifest (1.25), with the listing's name and descriptions
- `declarativeAgent.json`: the agent (schema 1.6), its instructions and conversation starters
- `ai-plugin.json`: the MCP plugin (schema 2.4), a `RemoteMCPServer` runtime with dynamic tool discovery, so new
  tools on the server reach Copilot without a new package
- `color.png` (192x192) and `outline.png` (32x32, white on transparent)

## Sign-in

Copilot signs people in through an auth config in Microsoft's Enterprise token store, which the plugin names by its
id (`reference_id`). Set it up once:

1. Register a client at `https://mcp.themachine.computer/oauth/register` with the redirect
   `https://teams.microsoft.com/api/platform/v1.0/oAuthRedirect` and `token_endpoint_auth_method`
   `client_secret_post`. Keep its client id and secret private.
2. On the control plane, keep that registration (`python -m cloud.mcp_shared keep <client_id>`, cloud
   docs/operations.md): unused registrations go after a day otherwise.
3. In the Teams Developer Portal (Tools, OAuth client registration), add one: base URL `https://mcp.themachine.computer`,
   any organization, this app's id, the client id and secret, authorization endpoint
   `https://app.themachine.computer/mcp/connect`, token and refresh endpoint `https://mcp.themachine.computer/oauth/token`,
   scope `read draft`, PKCE on. Its registration id is the auth config id.

## Build

    python3 scripts/m365_package.py out/the-machine-m365.zip <auth config id>

It checks the files against the Store's rules it can see (same name everywhere, 3 or more starters, no URLs in the
agent's texts, icon sizes) and writes the zip. Upload it in the Teams Developer Portal to validate, then submit it
in Partner Center (Microsoft 365 and Copilot program). Testing in Copilot needs a Microsoft 365 account with Copilot
and custom app upload turned on.
