# Palmier Pro Research Summary

Based on the documentation in your `infodoc` folder, here is a comprehensive summary of Palmier Pro, its capabilities, and how it integrates with Antigravity IDE.

## 1. What is Palmier Pro?
Palmier Pro is a modern, AI-native video editor designed specifically for macOS. Developed by Palmier, Inc. (a Y Combinator-backed startup), it integrates advanced generative AI models directly into the video editing timeline. 

> [!NOTE]
> Palmier Pro requires **macOS 26 (Tahoe)** or later and runs exclusively on **Apple Silicon** hardware.

## 2. Core Features
* **Timeline-Native AI Generation:** Allows generating videos and images directly on the timeline using SOTA models like Seedance, Kling, and Nano Banana Pro.
* **AI Agent Integration via MCP:** Exposes a Model Context Protocol (MCP) server at `http://127.0.0.1:19789/mcp`. This allows external AI agents (like the Antigravity Agent, Claude, or Cursor) to autonomously edit, trim, split, and organize footage.
* **In-App AI Assistant:** Includes a chat assistant for natural language editing commands.

## 3. Integration with Antigravity IDE
Since you previously asked about adding a new MCP server, this is likely what you were looking for! 

You can connect Antigravity IDE to Palmier Pro via MCP. This allows the Gemini agent in Antigravity to "see" and "edit" the Palmier Pro video timeline.

> [!TIP]
> **To connect Palmier Pro to Antigravity IDE:**
> Add a new MCP server with the URL: `http://127.0.0.1:19789/mcp` while the Palmier Pro application is running.

Using Antigravity is highly advantageous because it leverages your **Google AI Pro** subscription (Gemini 3.1 Pro / 3.5 Flash) to give you advanced AI capabilities, high rate limits, and a large context window for free.

## 4. Pricing Model
Palmier Pro uses a freemium model:
| Feature | Free Tier | Pro Tier ($29/mo) |
| :--- | :--- | :--- |
| **Core Video Editor** | Full Access | Included |
| **Exporting Video** | Unlimited (No Watermark) | Unlimited |
| **MCP Server Access** | Included (Connect Antigravity) | Included |
| **AI Asset Generation** | Not Included | 5,000 credits/month |
| **AI Models (SOTA)** | N/A | Access to Seedance, Kling, etc. |

> [!IMPORTANT]
> The core editing tools and the **MCP server are completely free**. You only need to pay if you want to use Palmier Pro's internal generative AI models for creating new video/image assets directly within their app.

## 5. Source Documents
* [Antigravity_Palmier_Integration.md](file:///Users/prajwal_home/workdirectory/Antigravity/16_palmierprowithantigravity/infodoc/Antigravity_Palmier_Integration.md)
* [Palmier_Pro_Research_Report.md](file:///Users/prajwal_home/workdirectory/Antigravity/16_palmierprowithantigravity/infodoc/Palmier_Pro_Research_Report.md)
* [Palmier_Pro_Usage_Guide.md](file:///Users/prajwal_home/workdirectory/Antigravity/16_palmierprowithantigravity/infodoc/Palmier_Pro_Usage_Guide.md)
