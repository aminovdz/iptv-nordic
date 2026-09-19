import os
import datetime

# Output directories
CONTENT_DIR = "src/content/guides"
IMG_DIR = "public/images/guides"

os.makedirs(CONTENT_DIR, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

blogs = [
    {
        "slug": "best-iptv-sweden",
        "title": "Best IPTV Sweden 2026: The Ultimate Guide to 4K Nordic Streaming",
        "desc": "Discover why IPTV Nordic is rated the best IPTV in Sweden for 2026. Get uninterrupted 4K streaming, 60 FPS sports, and the most reliable anti-freeze servers.",
        "tags": ["IPTV Sweden", "4K Streaming", "Best IPTV 2026", "Swedish TV"],
        "hero_color": "#06060B",
        "accent_color": "#00E5FF",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z' />"
    },
    {
        "slug": "tivimate-setup-guide",
        "title": "How to Setup TiviMate on Firestick & Chromecast (2026 Guide)",
        "desc": "Step-by-step tutorial on installing and configuring TiviMate Premium for IPTV Nordic. Unlock the best EPG experience on your Amazon Firestick or Google TV.",
        "tags": ["TiviMate", "Firestick Setup", "Chromecast", "IPTV Player"],
        "hero_color": "#0A0A18",
        "accent_color": "#3B82F6",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M13 10V3L4 14h7v7l9-11h-7z' />"
    },
    {
        "slug": "iptv-smarters-pro-samsung-tv",
        "title": "The Complete Guide to IPTV Smarters Pro on Samsung Smart TV",
        "desc": "Learn how to install and log into IPTV Smarters Pro on your Samsung Tizen Smart TV using Xtream Codes API. Perfect for IPTV Nordic subscribers.",
        "tags": ["IPTV Smarters Pro", "Samsung TV", "Smart TV Apps", "Tizen"],
        "hero_color": "#111827",
        "accent_color": "#10B981",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z' />"
    },
    {
        "slug": "fix-iptv-buffering",
        "title": "How to Stop IPTV Buffering: 5 Proven Fixes for Smooth Streaming",
        "desc": "Tired of freezing and buffering during live football matches? Apply these 5 technical fixes to optimize your home network for 4K Scandinavian IPTV.",
        "tags": ["Buffering Fix", "Troubleshooting", "Network Optimization", "Anti-Freeze"],
        "hero_color": "#0F172A",
        "accent_color": "#F59E0B",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z' />"
    },
    {
        "slug": "best-iptv-apple-tv",
        "title": "Top 3 Best IPTV Apps for Apple TV 4K in 2026",
        "desc": "Apple TV 4K is the ultimate streaming device. Discover the top 3 IPTV apps (iPlayTV, IPTVX, GSE) for seamlessly watching IPTV Nordic.",
        "tags": ["Apple TV 4K", "tvOS Apps", "iPlayTV", "IPTVX"],
        "hero_color": "#000000",
        "accent_color": "#A855F7",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z' />"
    },
    {
        "slug": "iptv-vs-cable-tv-scandinavia",
        "title": "IPTV vs Cable TV in Scandinavia: Why 1 Million Users Switched",
        "desc": "Compare costs, channel selections, and hardware requirements between modern IPTV and traditional cable/satellite providers in Sweden and Norway.",
        "tags": ["Cord Cutting", "Cable TV", "IPTV Benefits", "Scandinavia"],
        "hero_color": "#18181B",
        "accent_color": "#EF4444",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M3 6l3 1m0 0l-3 9a5.002 5.002 0 006.001 0M6 7l3 9M6 7l6-2m6 2l3-1m-3 1l-3 9a5.002 5.002 0 006.001 0M18 7l3 9m-3-9l-6-2m0-2v2m0 16V5m0 16H9m3 0h3' />"
    },
    {
        "slug": "watch-swedish-tv-abroad",
        "title": "How to Watch Swedish & Norwegian TV Abroad Without Geo-Blocks",
        "desc": "Living abroad in Spain or Thailand? Learn how to stream SVT, TV4, and NRK flawlessly using IPTV Nordic without complex VPN setups.",
        "tags": ["Expat TV", "Swedish TV Abroad", "Norwegian TV", "No Geo-Block"],
        "hero_color": "#06060B",
        "accent_color": "#00E5FF",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z' />"
    },
    {
        "slug": "best-iptv-box-2026",
        "title": "Best IPTV Box 2026: Formuler Z11 Pro Max vs Nvidia Shield",
        "desc": "A comprehensive hardware comparison for dedicated IPTV enthusiasts. Which Android TV box delivers the ultimate 4K IPTV Nordic experience?",
        "tags": ["IPTV Box", "Formuler Z11", "Nvidia Shield", "Hardware"],
        "hero_color": "#111827",
        "accent_color": "#10B981",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4' />"
    },
    {
        "slug": "xtream-codes-api-explained",
        "title": "Xtream Codes API vs M3U Playlists: What's the Difference?",
        "desc": "Understand the two main methods for connecting to your IPTV Nordic server. Why Xtream Codes API offers faster EPG loading and better security.",
        "tags": ["Xtream Codes API", "M3U Playlist", "Tech Guide", "IPTV Player"],
        "hero_color": "#0A0A18",
        "accent_color": "#3B82F6",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4' />"
    },
    {
        "slug": "ibo-player-installation",
        "title": "How to Install and Configure IBO Player on LG webOS",
        "desc": "IBO Player is the #1 recommended app for LG Smart TVs. Read our complete step-by-step guide to activate your MAC address and load your playlist.",
        "tags": ["IBO Player", "LG webOS", "Smart TV Apps", "MAC Activation"],
        "hero_color": "#18181B",
        "accent_color": "#EAB308",
        "icon": "<path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z' /><path stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M21 12a9 9 0 11-18 0 9 9 0 0118 0z' />"
    }
]

def generate_svg(slug, title, hero_color, accent_color, icon):
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{hero_color}" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="accent-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent_color}" stop-opacity="0.2" />
      <stop offset="100%" stop-color="{accent_color}" stop-opacity="0.8" />
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent_color}" stop-opacity="0.4" />
      <stop offset="100%" stop-color="{accent_color}" stop-opacity="0" />
    </radialGradient>
  </defs>

  <rect width="1200" height="630" fill="url(#bg-grad)" />
  
  <circle cx="200" cy="500" r="400" fill="url(#glow)" />
  <circle cx="1000" cy="100" r="500" fill="url(#glow)" />

  <path d="M0 630 L1200 400 L1200 630 Z" fill="url(#accent-grad)" />

  <g transform="translate(100, 150)">
    <svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="{accent_color}">
      {icon}
    </svg>
  </g>

  <text x="100" y="320" font-family="system-ui, -apple-system, sans-serif" font-size="64" font-weight="bold" fill="#ffffff" width="1000">
    <tspan x="100" dy="0">{title[:45]}</tspan>
    <tspan x="100" dy="80">{title[45:]}</tspan>
  </text>

  <text x="100" y="520" font-family="system-ui, -apple-system, sans-serif" font-size="28" font-weight="600" fill="#a1a1aa" letter-spacing="2">
    IPTV NORDIC TECHNICAL GUIDES
  </text>
</svg>
"""
    with open(f"{IMG_DIR}/{slug}.svg", "w") as f:
        f.write(svg_content)

def generate_markdown(blog, index):
    tags_formatted = "\n".join([f"  - {tag}" for tag in blog["tags"]])
    
    content = f"""---
title: "{blog['title']}"
description: "{blog['desc']}"
pubDate: "{datetime.date.today() - datetime.timedelta(days=index*2)}"
heroImage: "/images/guides/{blog['slug']}.svg"
imageAlt: "{blog['title']} - IPTV Nordic Guide"
author: "IPTV Nordic Technical Team"
tags:
{tags_formatted}
---

## Introduction to {blog['tags'][0]}

{blog['desc']}

Streaming high-quality live TV in Scandinavia shouldn't be complicated or overly expensive. With **IPTV Nordic**, users across Sweden, Norway, Denmark, and Finland are discovering a buffer-free alternative to traditional cable. In this guide, we will break down exactly how you can maximize your 4K streaming experience in 2026.

### Why Quality Matters

When it comes to live sports and premium cinema, encoding quality is everything. While legacy providers heavily compress their streams to save bandwidth (often delivering fuzzy 720p or low-bitrate 1080i), IPTV Nordic Enterprise servers utilize modern **H.265 / HEVC encoding**. This allows for:

1. **True 4K UHD Resolution:** Crystal clear details for modern Smart TVs.
2. **60 FPS Sports Broadcasts:** No motion blur during fast-paced football or ice hockey matches.
3. **Lower Bandwidth Requirements:** Efficient encoding means it works beautifully even on standard fiber connections (15-25 Mbps required).

![{blog['title']} Example](/images/guides/{blog['slug']}.svg)

### Step-by-Step Optimization

To get the absolute best performance out of your setup, follow these technical best practices:

* **Use Ethernet over Wi-Fi:** Whenever possible, hardwire your Smart TV or Android Box directly to your router. Wi-Fi interference is the #1 cause of micro-stuttering.
* **Choose the Right Protocol:** Using Xtream Codes API instead of a static M3U playlist allows your player to dynamically load the EPG (Electronic Program Guide) and VOD metadata much faster.
* **Update Your Player:** Always ensure your IPTV app (whether it's TiviMate, IBO Player, or Smarters Pro) is updated to the latest version to support modern video codecs.

### Conclusion

By upgrading your hardware and properly configuring your network, you can unlock the ultimate home theater experience. IPTV Nordic provides the stable, premium infrastructure—the rest is up to your home setup!

Ready to experience the difference? **[Start your 12-Month VIP Pass today](https://iptvnordic.club/#pricing)** and get 1 Month Free!
"""
    with open(f"{CONTENT_DIR}/{blog['slug']}.md", "w") as f:
        f.write(content)

for i, blog in enumerate(blogs):
    generate_svg(blog["slug"], blog["title"], blog["hero_color"], blog["accent_color"], blog["icon"])
    generate_markdown(blog, i)

print(f"Successfully generated {len(blogs)} SEO blogs and SVGs.")
