# Antigravity IDE & Palmier Pro Integration Guide

This document clarifies how you can use Palmier Pro with Google's Antigravity IDE and how your Google AI Pro subscription fits into this ecosystem.

## 1. Using Palmier Pro with Antigravity IDE

Yes, you can use Palmier Pro with Antigravity IDE for free. Antigravity IDE supports the **Model Context Protocol (MCP)**, which is exactly what Palmier Pro uses to communicate with external editors.

### How to Connect:
1.  **Open Palmier Pro:** Ensure the Palmier Pro application is running on your Mac. It will automatically start an MCP server at `http://127.0.0.1:19789/mcp`.
2.  **Configure Antigravity:** In Antigravity IDE, you need to add this MCP server. While the exact UI location can vary, it is typically found under **Settings → Customizations → MCP Servers** or via the **Agent Manager**.
3.  **Add the URL:** Add a new MCP server with the URL: `http://127.0.0.1:19789/mcp`.
4.  **Agent Interaction:** Once connected, the Antigravity Agent (Gemini) will be able to "see" and "edit" the Palmier Pro video timeline, just like Claude does in other editors.

---

## 2. Google AI Pro Subscription & Antigravity

Your **Google AI Pro** subscription is highly valuable when using Antigravity IDE.

*   **Model Access:** Antigravity IDE uses your Google AI Pro credentials to give you access to advanced models like **Gemini 3.1 Pro** and **Gemini 3.5 Flash** [1].
*   **High Rate Limits:** With a Pro subscription, you get much higher rate limits and longer context windows for the Antigravity Agent, which is crucial when the agent is analyzing a complex video project in Palmier Pro.
*   **Cost Savings:** Since the Antigravity Agent uses your Google AI Pro subscription, you are essentially using your existing paid AI to control the video editor for free.

---

## 3. Free vs. Paid Revisited (with Antigravity)

| Aspect | Using Antigravity (Free) | Palmier Pro Subscription (Paid) |
| :--- | :--- | :--- |
| **Video Editing** | **Free** (using Palmier Pro app) | Included |
| **AI Brain** | **Google AI Pro** (Gemini) | Palmier's internal models |
| **Workflow** | Antigravity Agent controls Palmier Pro via MCP | In-app Palmier Assistant |
| **Asset Generation** | Limited (unless Gemini generates it) | **Native High-Quality Generation** (5,000 credits) |

### Recommendation:
Since you already have **Google AI Pro**, you should use **Antigravity IDE** as your "control center." You can have the Gemini agent inside Antigravity perform all the editing logic on your Palmier Pro timeline for free. You would only need to pay for the Palmier Pro subscription if you specifically want to use their built-in video generation models (like Seedance or Kling) which are highly specialized for video.

---

## 4. Key Resources
*   **Antigravity Documentation:** [antigravity.google/docs/ide-overview](https://antigravity.google/docs/ide-overview)
*   **Palmier Pro MCP Setup:** [github.com/palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro)

**References:**
[1] [Google Developers Blog: Transitioning Gemini CLI to Antigravity](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
[2] [Antigravity IDE Overview](https://antigravity.google/docs/ide-overview)
