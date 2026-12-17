---
title: "How to Setup TiviMate on Firestick & Google TV (2026 Configuration Guide)"
description: "Technical tutorial for installing and configuring TiviMate on Amazon Fire TV Stick 4K, Chromecast with Google TV, and Nvidia Shield for legal FTA/home-tuner playlists."
pubDate: "2026-09-17"
updatedDate: "2026-12-17"
heroImage: "/images/guides/tivimate-setup-guide.svg"
imageAlt: "TiviMate configuration guide on Amazon Firestick and Google TV"
author: "Nordic Streaming Tech Editorial Team"
tags:
  - TiviMate
  - Firestick Setup
  - Google TV
  - Android TV
---

**TiviMate** is widely considered the gold-standard IPTV player for **Amazon Fire TV Stick**, **Chromecast with Google TV**, **Nvidia Shield**, and Android TV televisions (Sony, Philips, TCL). It delivers an instant cable-box TV guide (EPG), 7-day catch-up playback, multi-screen sports viewing, and clean channel group management.

This 2026 guide walks through installing TiviMate on Firestick or Google TV, loading your own lawful free-to-air (FTA), local HDHomeRun/TVHeadend, or licensed playlist, and optimizing playback for 50 Hz European video output. *(Note: TiviMate is an empty media player — neither TiviMate nor this website provides TV channels.)*

---

## 1. Installing TiviMate on Google TV / Android TV (Play Store Method)

If you use a **Chromecast with Google TV**, **Nvidia Shield**, **Xiaomi TV Box**, or an Android Smart TV:

1. Open the **Google Play Store** from your TV home screen.
2. Search for **TiviMate IPTV Player** (published by Armobsoft FZE).
3. Click **Install**, then **Open**.
4. Skip directly to **Section 3 (Connecting Xtream Codes API)** below.

---

## 2. Sideloading TiviMate on Amazon Fire TV Stick (4K / 4K Max)

Because TiviMate is not listed in the Amazon Appstore, Firestick users install it safely in 2 minutes using Amazon's official **Downloader** app:

### Step A: Enable Developer Options on Firestick
1. From the Firestick Home Screen, go to **Settings (gear icon) → My Fire TV → About**.
2. Highlight your device name (e.g., *Fire TV Stick 4K Max*) and press the **Select (center)** button **7 times rapidly** until you see *"No need, you are already a developer."*
3. Press **Back**, open the newly revealed **Developer Options** menu, and select **Install Unknown Apps**.

### Step B: Install Downloader & Download TiviMate
1. Return to the Home Screen, open **Find → Search**, type **Downloader**, and install the orange **Downloader by AFTVnews** app.
2. Go back to **Settings → My Fire TV → Developer Options → Install Unknown Apps** and toggle **Downloader** to **ON**.
3. Open **Downloader**, grant storage permission if prompted, and enter the official TiviMate APK URL (`tivimate.com`) or verified Downloader shortcode (`272483`) in the URL bar, then click **Go**.
4. When the download finishes, click **Install**, then **Open** (you can click **Delete** on the `.apk` installer afterwards to save Firestick storage).

---

## 3. Connecting Your Lawful Playlist or Local Tuner Server

1. On the TiviMate welcome screen, select **Add playlist**.
2. Choose **M3U playlist** (for legal free-to-air M3U links or local HDHomeRun / TVHeadend network tuners) or **Xtream codes** if your licensed operator provides API credentials.
3. Enter your exact URL or server credentials with no trailing spaces and select **Next**.
4. Name your playlist cleanly (e.g., `Local FTA TV`) and select **Done**.

---

## 4. Essential TiviMate Settings for 50 Hz European Broadcasts

To keep live broadcasts smooth on European 50 FPS video feeds, adjust these four settings in **Settings (long-press Left / Gear icon)**:

| Menu Path | Recommended Setting | Benefit |
|---|---|---|
| **Settings → Playback → Buffer size** | `Normal` (fiber) or `Large` (Wi-Fi/5G) | Eliminates micro-pauses caused by Wi-Fi jitter without excessive delay. |
| **Settings → Playback → Auto frame rate (AFR)** | `ON` (Match frame rate) | Automatically switches TV output to 50Hz for European/Nordic broadcasts so football pans stay butter-smooth. |
| **Settings → Playback → Audio decoder** | `Hardware` (enable Passthrough if using soundbar) | Prevents audio drift on Dolby 5.1 channels. |
| **Settings → EPG → Update interval** | `12 hours` + **Update on app start: ON** | Keeps Swedish, Norwegian, Danish, and Finnish program guides accurate. |

### Declutter Your TV Guide (Pro Tip)
Press and hold **Select** on any channel group → **Manage groups** → hide countries you never watch so only `Sweden`, `Norway`, `Denmark`, `Finland`, `UK`, and `Sports 4K` appear in your guide.

---

## 5. Free vs. TiviMate Premium — Do You Need Premium?

* **Free Version:** Supports 1 playlist and live TV channels only (no VOD, no Catch-Up, no Favorites, no Multi-View).
* **TiviMate Premium (~€10/yr or ~€34 lifetime for 5 devices):** Unlocks VOD Movies & Series, 7-day Catch-Up, Favorites, Multi-Screen (watch up to 4 live matches simultaneously), Custom EPG, and Scheduled Recording.

If you plan to use TiviMate daily on Firestick or Shield, **TiviMate Premium** is strongly worth activating through `tivimate.com` or the TiviMate Companion app.

---

## 6. Quick Troubleshooting

* **"Error 401 / 403" or Playlist Won't Load:** Double-check for accidental spaces added by the Firestick on-screen keyboard after your username or password, and verify your subscription is active.
* **EPG Shows "No Information":** Go to **Settings → EPG → Clear EPG**, then click **Update EPG** and wait 60 seconds.
* **Buffering During Live Matches:** Check our [5 Proven Fixes for IPTV Buffering](/guides/fix-iptv-buffering/) (DNS `1.1.1.1`, 5 GHz Wi-Fi or Ethernet adapter, and buffer tuning).

For licensed Nordic live TV and sports apps on Google TV / Fire TV, check our [Official Nordic Broadcasters Directory](/sports/).
