# Palmier Pro: Comprehensive Research Report

**Author:** Manus AI
**Date:** June 21, 2026

## Executive Summary

Palmier Pro is a newly launched, AI-native video editor designed specifically for macOS. Developed by Palmier, Inc., a Y Combinator-backed startup founded by Marcos Rico Peng and Harrison, the application integrates advanced generative AI models directly into the video editing timeline. Its standout feature is the ability to connect with AI agents like Claude, Codex, and Cursor via a Model Context Protocol (MCP) server, allowing these agents to edit, organize, and generate footage autonomously within the project. The core video editor is open-source and free to use, while generative AI features operate on a credit-based subscription model.

## Core Features and AI Integration

Palmier Pro is built from scratch using Swift (Swift 6.2, SwiftUI + AppKit, AVFoundation) and is positioned as a modern alternative to traditional non-linear editors (NLEs) like Adobe Premiere Pro, but with a native AI-first approach [1].

### Timeline-Native AI Generation
Unlike traditional workflows that require jumping between AI generation tools and editing software, Palmier Pro allows users to generate videos and images directly on the timeline. It supports state-of-the-art (SOTA) models such as Seedance, Kling, and Nano Banana Pro [1]. Users can specify resolution, duration, and aspect ratio, and use first and last frames to lock the opening and closing of a clip [2].

### AI Agent Integration via MCP
The most innovative aspect of Palmier Pro is its integration with external AI agents. When the application is open, it exposes an MCP server via HTTP (`http://127.0.0.1:19789/mcp`). This allows developers and creators to connect agents like Claude Code, Claude Desktop, Codex, and Cursor directly to the editor [1]. 

Once connected, the AI agent can:
* Generate images, video, and audio and place them directly on the timeline.
* Trim, split, reorder, and adjust clips with full project context.
* Rerun or tweak AI-generated clips by modifying prompts [2].

### In-App AI Assistant
For users who prefer not to use external agents, Palmier Pro includes a built-in AI assistant. Users can describe the desired shot or edit in plain language, reference specific images using the `@` symbol, and have the chat generate assets and place them on the timeline [2].

## Open-Source Status and Technical Details

Palmier Pro embraces an open-source ethos for its core functionality while monetizing its generative AI capabilities.

| Component | Status | License | Notes |
| :--- | :--- | :--- | :--- |
| Core Video Editor | Open Source | GPLv3 | Free to use without an account [1]. |
| MCP Server | Open Source | GPLv3 | Allows connection to external AI agents [1]. |
| Agent Chat | Open Source | GPLv3 | Built-in AI assistant interface [1]. |
| Generative AI Processing | Closed Source | Proprietary | Requires login and a paid subscription for credits [1]. |

### System Requirements
Palmier Pro is highly optimized for modern Apple hardware. It requires macOS 26 (Tahoe) or later and runs exclusively on Apple Silicon (arm64) [1] [3]. It is distributed as a non-sandboxed Developer ID app [3].

## Pricing Model

Palmier Pro offers a freemium pricing model, separating the core editing tools from the generative AI features.

* **Free Tier:** The core video editor and the MCP server are completely free to use. Users can download the app without creating an account and use it as a standard video editor (similar to CapCut or Premiere Pro). Exporting and basic editing remain free [1] [2].
* **Paid Subscriptions:** Generative AI features (image, video, and audio generation) require an account and a subscription plan. The "Pro" plan is priced at $29/month (currently discounted from $49/month or $99/month depending on the source) and includes 5,000 credits per month for generation [4].

## Company Background and Founders

Palmier, Inc. is a Y Combinator-backed startup. The company was founded by Marcos Rico Peng (CEO) and Harrison (CTO), both graduates of UC Berkeley with degrees in Electrical Engineering and Computer Science [5]. 

Prior to Palmier Pro, the company developed "Palmier," an AI coding agent designed to understand codebases, automate code reviews, and fix bugs [5] [6]. The pivot or expansion to Palmier Pro leverages their expertise in AI agents and sandboxed environments, applying it to the creative field of video editing. Marcos Rico Peng is also known for his background as an infrastructure engineer at LinkedIn and his journey as a professional swimmer training for the Paris Olympics [5].

## Market Reception

The launch of Palmier Pro has generated significant interest, particularly among developers and AI enthusiasts. The ability to have Claude directly edit a video timeline is seen as a major leap forward in AI-assisted creative workflows. The GitHub repository quickly gained traction, appearing on GitHub trending lists [7]. Users have praised the seamless integration and the open-source nature of the core editor, noting that it fundamentally changes the video editing paradigm by moving from "AI-assisted" to "AI-native" [8].

## References

[1] [Palmier Pro GitHub Repository README](https://github.com/palmier-io/palmier-pro/blob/main/README.md)
[2] [Palmier Pro Official Documentation](https://www.palmier.io/docs)
[3] [Palmier Pro AGENTS.md](https://github.com/palmier-io/palmier-pro/blob/main/AGENTS.md)
[4] [Palmier Pro Pricing Page](https://www.palmier.io/pricing)
[5] [Palmier Y Combinator Company Profile](https://www.ycombinator.com/companies/palmier)
[6] [Palmier Official Website](https://www.palmier.io/)
[7] [Trendshift: palmier-io/palmier-pro](https://trendshift.io/repositories/41342)
[8] [Instagram Reel: Work natively inside a real video editor](https://www.instagram.com/reel/DZuknMxprQX/)
