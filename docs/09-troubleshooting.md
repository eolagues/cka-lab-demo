# Troubleshooting

| What you see | What to do |
|---|---|
| The page does not open | Check that the VPN is connected and that the dCloud session is still active |
| The page opened before and now it does not | The VPN may have disconnected: connect it again and reload |
| "Your connection is not private" | It is expected. Click **Advanced** and **Proceed**. See [Access the lab](01-access.md) |
| The terminal is blank or does not respond | Reload the page |
| Something is red in [Environment Nodes Health](08-health.md) before you start | Wait two minutes and click **Check now**: the servers may still be booting |
| A line with *(initial state)* is red | It is normal if you already solved that question |
| `kubectl` shows objects you do not expect | You are on another server. Run `exit` and connect to the server of the question |
| A question does not turn green | In the answer sheet click **Check** on that question to see which task is missing |
| You want to start a question again | Use **Reset**. See [Reset a question](06-reset.md) |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | It only happens if you use SSH from your own computer after another session. Use the Terminal tab |

## Is my work saved?

Your work stays while the dCloud session is active. When the session ends, everything goes back to the version saved by the owner of the lab.

## Need help?

If you have any question or a problem that is not in this guide, contact us by **Webex** or **email**:

| Name | Webex / Email |
|---|---|
| Eduardo Olague | [eolagues@cisco.com](mailto:eolagues@cisco.com) |
| Cinthya Lima | [cilima@cisco.com](mailto:cilima@cisco.com) |
