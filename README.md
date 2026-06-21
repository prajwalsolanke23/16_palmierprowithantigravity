# Palmier Pro Cinematic Automator: "SOL 36: Stranded"

## What is this?
This project is a suite of Python automation scripts designed to programmatically construct a 60-second, 16:9 cinematic short film directly inside the **Palmier Pro** non-linear video editor. 

It leverages Palmier Pro's local Model Context Protocol (MCP) server API to bypass manual editing entirely. By running a single Python script, you can assemble a sprawling 4-Act narrative sequence utilizing 22 static images, perfectly synced to a driving rock audio track.

## Why does it exist?
This project was built to demonstrate how to extract massive cinematic value out of Palmier Pro's 100% Free Tier. Instead of paying for AI video generation or complex plugins, this script relies on pure programmatic editing techniques to bring static images to life:
*   **Zero-Gravity Drifts:** Programmatic X/Y native `position` and `scale` keyframes that simulate weightless floating camera movements.
*   **The Looped Hyper-Montage:** Rapidly flashing images on exact 15-frame intervals to create frantic, adrenaline-fueled action sequences.
*   **Exposure Ducking:** Automatically ducking background video opacity to `60%` when heavy, spaced-out sci-fi text (like `S U R V I V E`) appears on the screen, ensuring perfect readability.
*   **Audio-Synced Smash Cuts:** Bypassing dreamy crossfades for brutal hard cuts that snap perfectly onto heavy guitar transients.
## Project Structure & Files

This repository is highly streamlined and contains only the essential files needed to execute the cinematic sequence:

*   **`build_60s_timeline_v2.py` (The Master Script)**: The finalized script that executes the 60-second cinematic sequence with Exposure Ducking, Looped Hyper-Montages, and brutal Audio-Synced Smash Cuts.
*   **`cleanup_media.py`**: A utility script used to forcefully purge junk files from the Palmier Pro media library, ensuring a clean slate.
*   **`README.md`**: This documentation file.

## Setup & Installation

If you have just cloned this repository from GitHub, follow these initial setup steps:

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/your-username/16_palmierprowithantigravity.git
    cd 16_palmierprowithantigravity
    ```
2.  **Environment Check:**
    These scripts use only native Python 3 libraries (`urllib` and `json`). There is no need to create a virtual environment or run `pip install`! Simply ensure Python 3 is installed on your system (`python3 --version`).

## How to use it (From Scratch)
Follow these exact steps to rebuild the entire cinematic sequence from a completely blank state:

1.  **Launch Palmier Pro:** Open the `PalmierPro.app` included in this repository (e.g., by running `open ./PalmierPro.app` in your terminal, or double-clicking it in Finder). Ensure your local Model Context Protocol (MCP) server is enabled and running at `http://127.0.0.1:19789`.
2.  **Import Your Media:** Manually drag and drop exactly **22 distinct images** (from your storyboard or PDFs) and the continuous **AC/DC audio track** into your Palmier Pro Media Library. 
3.  **Clean Your Library (Optional):** If your library is cluttered with failed generations or unwanted files, open your terminal and run the cleanup utility to wipe out any junk assets:
    ```bash
    python3 cleanup_media.py
    ```
4.  **Execute the Director's Cut:** With your media ready, run the Master Script to programmatically generate the entire 60-second sequence. This will automatically clear any existing timeline, lay down the 22 clips over the audio track, and natively apply all Zero-Gravity drifts and opacity crossfades.
    ```bash
    python3 build_60s_timeline_v2.py
    ```
5.  **Watch the Magic:** Click back over to Palmier Pro and hit **Play** to watch your completely automated cinematic short film!

---
*Made with lub by prajwal*
