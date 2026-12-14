---
title: "How to Setup TiviMate on Firestick & Google TV (2026 Step-by-Step Guide)"
description: "Complete tutorial for installing TiviMate on Amazon Fire TV Stick 4K, Chromecast with Google TV, and Nvidia Shield, connecting Xtream Codes API, and tuning buffer & EPG settings."
pubDate: "2026-09-17"
updatedDate: "2026-12-14"
heroImage: "/images/guides/tivimate-setup-guide.svg"
imageAlt: "TiviMate setup guide on Amazon Firestick and Google TV"
author: "IPTV Nordic Technical Team"
tags:
  - TiviMate
  - Firestick Setup
  - Google TV
  - Android TV
---

**TiviMate** is widely considered the gold-standard IPTV player for **Amazon Fire TV Stick**, **Chromecast with Google TV**, **Nvidia Shield**, and Android TV televisions (Sony, Philips, TCL). It delivers an instant cable-box TV guide (EPG), 7-day catch-up playback, multi-screen sports viewing, and clean channel group management.

This 2026 guide walks through every step of installing TiviMate on Firestick or Google TV, adding your IPTV Nordic Xtream Codes login, and optimizing playback for 50/60 FPS Scandinavian sports.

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

## 3. Connecting Your IPTV Nordic Account via Xtream Codes

Always choose **Xtream Codes login** instead of a raw M3U URL — it automatically configures live channels, movies/series (VOD), 7-day catch-up, and EPG in one step.

1. On the TiviMate welcome screen, select **Add playlist**.
2. Choose **Xtream codes** (not M3U playlist or Stalker portal).
3. Enter the exact credentials sent to your WhatsApp or Email:
   * **Server address:** Include `http://` (and port if specified), with no trailing space.
   * **Username:** Your IPTV Nordic username.
   * **Password:** Your IPTV Nordic password.
   * Check **Include VOD** if you want Scandinavian movies and series loaded alongside live TV.
4. Select **Next**. TiviMate will process your playlist and show the total channel and VOD counts.
5. Give your playlist a friendly name (`IPTV Nordic`) and select **Done**.

---

## 4. Essential TiviMate Settings for Nordic 4K & 60 FPS Sports

To get rock-solid matchday performance during Allsvenskan, Eliteserien, SHL, and Champions League games, adjust these four settings in **Settings (long-press Left / Gear icon)**:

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

Want to test TiviMate right now? Request a [free 24-hour IPTV Nordic trial](/#pricing) on WhatsApp and receive your Xtream Codes login in under 2 minutes.
