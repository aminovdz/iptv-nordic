---
title: "How to Install and Configure IBO Player on LG webOS & Samsung Smart TV (2026)"
description: "Step-by-step guide to installing IBO Player and IBO Player Pro on LG webOS and Samsung Tizen Smart TVs, finding your Device ID & Key, and uploading your IPTV Nordic Xtream or M3U playlist."
pubDate: "2026-09-01"
updatedDate: "2026-12-14"
heroImage: "/images/guides/ibo-player-installation.svg"
imageAlt: "IBO Player installation and configuration guide on LG webOS Smart TV"
author: "IPTV Nordic Technical Team"
tags:
  - IBO Player
  - LG webOS
  - Samsung Smart TV
  - MAC Activation
---

If you own an **LG OLED, QNED, or NanoCell Smart TV running webOS** (or a Samsung Tizen TV) and want to watch Scandinavian 4K channels without buying an external streaming box, **IBO Player** and **IBO Player Pro** are among the fastest, lightest native IPTV players available. Unlike older Smart TV apps that crash on large channel libraries, IBO Player handles Nordic EPG guides, 50/60 FPS sports streams, and multi-language subtitles cleanly.

This walkthrough covers the exact steps to install IBO Player on LG webOS, locate your MAC Address (Device ID) and Device Key, upload your IPTV Nordic credentials, and fix the most common LG Smart TV playback quirks.

---

## 1. Important Note Before Installing IBO Player

IBO Player is a **media player application only** — it does not include any TV channels by default. You need two separate things:

1. **The IBO Player App License:** IBO Player includes a free **7-day trial** on your TV. After 7 days, the app developer charges a one-time or annual activation fee (~€8 lifetime) through their official portal.
2. **An Active IPTV Playlist:** Your M3U URL or **Xtream Codes API** credentials (Server URL, Username, Password) from [IPTV Nordic](/#pricing) — or a free 24-hour trial line to test first.

---

## 2. How to Install IBO Player on LG Smart TV (webOS)

Follow these steps directly on your LG Magic Remote:

1. Press the **Home** button on your LG remote and open the **Apps** tile (or **LG Content Store** on webOS 4.x / 5.x models).
2. Select the **Search (magnifying glass)** icon in the upper-right corner.
3. Type **IBO Player** or **IBO Player Pro** using the on-screen keyboard.
4. Select the official app from the results and click **Install**.
5. Once installation finishes, click **Launch**.

> **Can’t find IBO Player on an older LG TV?** LG TVs manufactured before 2018 (webOS 3.0 and earlier) sometimes restrict newer store builds. Check **Settings → Support → Software Update** first. If it still does not appear, consider using an external [Firestick with TiviMate](/guides/tivimate-setup-guide/) or [Apple TV 4K](/guides/best-iptv-apple-tv/).

---

## 3. Finding Your Device ID (MAC Address) and Device Key

When you open IBO Player for the first time, the welcome screen displays two unique identifiers tied to your television's network hardware:

* **Device ID (MAC Address):** A 12-character hexadecimal code formatted like `a4:5e:60:1c:9b:22`.
* **Device Key:** A 6-digit numeric security code (for example `482915`).

Take a clear photo of this screen with your smartphone so you don't mistype letters (`0` vs `O`, or `1` vs `l`). Keep the TV on this screen while completing the next step on your phone or laptop.

---

## 4. Uploading Your IPTV Nordic Playlist via the Web Portal

You do not need to type long server URLs with a TV remote. IBO Player lets you upload everything from a web browser:

1. On your phone or computer, visit the official IBO Player portal shown on your TV screen (`iboproapp.com` or `iboplayer.com`, depending on whether you installed IBO Player Pro or classic IBO Player).
2. Click **Manage Playlists** (or **Login**).
3. Enter your TV's **Device ID (MAC Address)** and **Device Key**, complete the verification prompt, and sign in.
4. Choose **Add XC Playlist** (recommended over flat M3U because Xtream Codes loads EPG and VOD categories much faster on LG webOS).
5. Fill in the fields provided by IPTV Nordic:
   * **Playlist Name:** `IPTV Nordic`
   * **Host / Server URL:** Exact URL from your welcome message (including `http://` and port if provided)
   * **Username:** Your assigned username
   * **Password:** Your assigned password
6. Click **Save**.
7. Return to your LG Smart TV, exit IBO Player completely (or press **Reload / Refresh Playlist**), and reopen the app. Your Scandinavian channel bouquets (`Sweden`, `Norway`, `Denmark`, `Finland`, `Sports 60FPS`, `VOD`) will populate automatically within 15–30 seconds.

---

## 5. Recommended IBO Player Settings for LG webOS

After loading your channels, tweak these four settings inside IBO Player to prevent audio sync drift and stutter during live sports:

| Setting | Recommended Value | Why It Helps on LG webOS |
|---|---|---|
| **Stream Format** | `MPEG-TS (.ts)` (or `HLS` if on Wi-Fi) | `.ts` gives faster channel zapping on Nordic fiber; switch to `.m3u8` (HLS) if you see brief pauses on Wi-Fi. |
| **Time Shift / EPG Offset** | `0` (CET/CEST) or `+1` (Finland EET) | Aligns SVT, TV4, NRK, DR, and Yle program schedules with local wall-clock time. |
| **Hide Unused Groups** | Hide non-Nordic groups | Reduces RAM usage on LG webOS and speeds up app startup significantly. |
| **LG TruMotion** | Off or Cinema Clear | Prevents artificial soap-opera judder on native 50/60 FPS football and SHL hockey feeds. |

---

## 6. Troubleshooting Common IBO Player Errors on LG TVs

### "Playlist is Not Working" or Empty Screen
* **Cause:** A typo in the Server URL (missing trailing slash or extra space) or selecting M3U instead of Xtream Codes (`Add XC Playlist`).
* **Fix:** Log back into the IBO web portal, verify zero leading/trailing spaces in the username/password, and re-save.

### Audio Works, But Black Screen on 4K Channels
* **Cause:** Older LG webOS chipsets occasionally struggle with 10-bit HEVC streams when the wrong player engine is selected.
* **Fix:** Inside IBO Player **Settings → Player Selection**, switch between the built-in **Native Player** and **VLC / Exo** engine, then reopen the channel.

### MAC Address Changed After Switching from Wi-Fi to Ethernet
* **Cause:** LG TVs have **two different MAC addresses** — one for Wi-Fi and one for the wired LAN Ethernet port!
* **Fix:** Always connect your preferred network method (ideally wired Ethernet) *before* activating your IBO Player license so your license binds to the MAC address you actually use.

---

## 7. Frequently Asked Questions

### Is IBO Player better than IPTV Smarters on LG webOS?
On LG webOS, IBO Player generally launches faster and handles large playlists with fewer out-of-memory reloads than IPTV Smarters. If you own a Samsung TV, see our [IPTV Smarters Pro Samsung TV guide](/guides/iptv-smarters-pro-samsung-tv/) to compare both options.

### Does IBO Player support 7-day catch-up and Nordic subtitles?
Yes. When connected via Xtream Codes API, IBO Player supports 7-day catch-up on compatible Scandinavian channels and lets you toggle Swedish, Norwegian, Danish, Finnish, and English subtitles on VOD titles.

### Need Help Loading Your Playlist?
If you want to test IBO Player on your LG or Samsung TV before purchasing a license, request a [free 24-hour IPTV Nordic trial](/#pricing) or message our support team on [WhatsApp](https://wa.me/18036582620) for step-by-step setup help. Also see our [buffering troubleshooting checklist](/guides/fix-iptv-buffering/) if your TV is far from your router.
