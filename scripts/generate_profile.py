#!/usr/bin/env python3
"""
Daothecreator — Volumetric Darkness, First-Person Glass Refraction & Etched Alchemical Tiles Generator.
Pure Python 3 stdlib. Generates 4K-precision SMIL + CSS SVG assets for GitHub Profile README.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import math
import random
import sys
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


# =============================================================================
# 32 AUTHENTIC HISTORICAL ALCHEMICAL VECTOR GLYPHS (100x100 coordinate space)
# Drawn from Newton's Chymistry, Paracelsus (Tria Prima), Valentine (1671),
# Geoffroy (1718), and Bergman (1775). Never labeled or explained on tiles.
# =============================================================================
ALCHEMICAL_GLYPHS: dict[str, str] = {
    # 1. Squared Circle / Quintessence (17th c.)
    "quintessence": "M50,12 A38,38 0 1,0 50,88 A38,38 0 1,0 50,12 M50,14 L82,69 L18,69 Z M34,39 L66,39 L66,69 L34,69 Z M50,45 A9,9 0 1,0 50,63 A9,9 0 1,0 50,45",
    # 2. Black Sulfur (U+1F70F, Newton)
    "black_sulfur": "M24,24 L76,24 L50,62 Z M50,62 L50,88 M36,72 L64,72 M39,81 L61,81",
    # 3. Salt (U+1F714)
    "salt": "M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M18,50 L82,50",
    # 4. Sulfur (U+1F70D)
    "sulfur": "M50,14 L76,56 L24,56 Z M50,56 L50,88 M35,72 L65,72",
    # 5. Alembic (U+1F765)
    "alembic": "M34,82 L34,54 C34,36 42,26 50,26 C58,26 66,36 66,54 L66,82 Z M44,27 C52,18 68,20 82,42 M30,82 L70,82",
    # 6. Sol / Gold (U+2609)
    "sol": "M50,16 A34,34 0 1,0 50,84 A34,34 0 1,0 50,16 M50,46 A4,4 0 1,0 50,54 A4,4 0 1,0 50,46",
    # 7. Antimony (U+2641)
    "antimony": "M50,42 A22,22 0 1,0 50,86 A22,22 0 1,0 50,42 M50,14 L50,42 M36,26 L64,26",
    # 8. Air (U+1F701)
    "air": "M50,16 L82,78 L18,78 Z M26,44 L74,44",
    # 9. Iron / Mars (U+2642)
    "mars": "M42,38 A22,22 0 1,0 42,82 A22,22 0 1,0 42,38 M57,44 L80,21 M62,21 L80,21 L80,39",
    # 10. Mercury / Quicksilver (U+263F)
    "mercury": "M35,16 C35,28 65,28 65,16 M50,30 A17,17 0 1,0 50,64 A17,17 0 1,0 50,30 M50,64 L50,88 M37,76 L63,76",
    # 11. Sublimation (U+1F75E)
    "sublimation": "M18,74 L82,74 M18,58 L36,58 A14,14 0 0,1 64,58 L82,58 M50,24 L50,44 M42,32 L50,24 L58,32",
    # 12. Arsenic (U+1F73A)
    "arsenic": "M18,62 L40,26 L62,62 Z M38,62 L60,26 L82,62 Z M14,62 L86,62",
    # 13. Fire (U+1F702)
    "fire": "M50,16 L83,78 L17,78 Z",
    # 14. Water (U+1F704)
    "water": "M17,22 L83,22 L50,84 Z",
    # 15. Luna / Silver (U+263D)
    "luna": "M62,18 A32,32 0 1,0 62,82 A24,28 0 1,1 62,18 Z",
    # 16. Spirit of Wine (U+1F708)
    "spirit_wine": "M28,24 L50,76 L72,24 M26,48 L74,48 M50,16 L50,86",
    # 17. Platinum (Bergman)
    "platinum": "M36,24 A24,24 0 1,0 36,76 A17,21 0 1,1 36,24 M64,28 A22,22 0 1,0 64,72 A22,22 0 1,0 64,28 M64,47 A3,3 0 1,0 64,53 A3,3 0 1,0 64,47",
    # 18. Copper / Venus (U+2640)
    "venus": "M50,16 A22,22 0 1,0 50,60 A22,22 0 1,0 50,16 M50,60 L50,88 M36,74 L64,74",
    # 19. Quintessence Star (U+1F700)
    "aether": "M50,14 L61,82 L20,38 L80,38 L39,82 Z",
    # 20. Nitre / Saltpeter (U+1F715)
    "nitre": "M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M50,18 L50,82",
    # 21. Bismuth (Bergman U+1F718)
    "bismuth": "M34,20 C34,36 66,36 66,20 M50,36 A20,20 0 1,0 50,76 A20,20 0 1,0 50,36 M32,84 L68,84",
    # 22. Tin / Jupiter (U+2643)
    "jupiter": "M26,34 C26,18 48,18 48,34 C48,48 34,56 26,64 L76,64 M62,24 L62,86",
    # 23. Lodestone / Magnes (U+1F753)
    "lodestone": "M28,78 L28,42 A22,22 0 0,1 72,42 L72,78 M20,78 L36,78 M64,78 L80,78 M50,32 L50,66",
    # 24. Lead / Saturn (U+2644)
    "saturn": "M34,16 L34,74 M22,28 L46,28 M34,46 C48,34 68,40 66,58 C64,70 54,78 68,84",
    # 25. Vitriol (U+1F716)
    "vitriol": "M50,20 A30,30 0 1,0 50,80 A30,30 0 1,0 50,20 M50,20 L50,80 M20,50 L80,50 M20,20 L20,80 M80,20 L80,80",
    # 26. Caput Mortuum (U+1F74E)
    "caput_mortuum": "M50,18 A30,30 0 1,0 50,78 A30,30 0 1,0 50,18 M38,42 A4,4 0 1,0 38,50 A4,4 0 1,0 38,42 M62,42 A4,4 0 1,0 62,50 A4,4 0 1,0 62,42 M50,58 A4,4 0 1,0 50,66 A4,4 0 1,0 50,58",
    # 27. Earth (U+1F703)
    "earth": "M18,22 L82,22 L50,84 Z M26,56 L74,56",
    # 28. Sal Ammoniac (U+1F739)
    "sal_ammoniac": "M50,14 L50,86 M14,50 L86,50 M24,24 L76,76 M76,24 L24,76",
    # 29. Cinnabar (U+1F713)
    "cinnabar": "M50,16 L50,84 M28,32 C28,20 72,20 72,32 C72,44 28,44 28,56 C28,68 72,68 72,56 M34,74 L66,74",
    # 30. Phosphorus (Bergman)
    "phosphorus": "M50,14 L76,52 L24,52 Z M50,52 L50,86 M34,64 L66,64 M34,76 L66,76",
    # 31. Amalgam (U+1F75B)
    "amalgam": "M22,68 C22,42 38,24 50,24 C62,24 78,42 78,68 M34,68 C34,50 42,38 50,38 C58,38 66,50 66,68 M22,76 L78,76",
    # 32. Calcination / Quicklime (U+1F741)
    "calcination": "M50,22 A26,26 0 1,0 50,74 A26,26 0 1,0 50,22 M50,12 L50,86 M22,48 L12,48 M78,48 L88,48",
}


def compute_seed(explicit_seed: int | None = None) -> int:
    if explicit_seed is not None:
        return explicit_seed
    now = dt.datetime.now(dt.timezone.utc)
    slot = now.hour // 6
    digest = hashlib.sha256(f"void-{now.strftime('%Y-%m-%d')}-Q{slot}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16)


def build_void_hero_svg(seed: int) -> str:
    """
    4K-scaled volumetric darkness hero (1920x700):
    - First-person observer light source refracting on ultra-thin black-glass bevels
    - 3 aperiodic liquid mercury spheres inflating, imploding with specular flash, emitting kinetic ripple waves
    - Fibrous melted-polymer black smoke filaments
    - Photorealistic white / sky-blue comet sparks leaving ~1s razor-thin luminous scratches
    - Fleeting presence of another observer with a diffused veil of light in the dark mist
    """
    rng = random.Random(seed)

    # 3 aperiodic mercury implosion sites in the dark periphery around the glass frame
    mercury_sites = [
        (rng.randint(170, 310), rng.randint(150, 290), 23, 0),
        (rng.randint(1580, 1740), rng.randint(170, 340), 37, 7),
        (rng.randint(240, 420), rng.randint(500, 610), 53, 15),
    ]

    mercury_blocks = []
    for idx, (mx, my, dur, begin) in enumerate(mercury_sites):
        # Inflate 0..0.44 -> Implode 0.44..0.50 -> Flash at 0.50 -> Ripples 0.50..0.88 -> Silence
        mercury_blocks.append(f'''    <!-- Liquid Mercury Implosion #{idx + 1} -->
    <g transform="translate({mx}, {my})">
      <!-- Expanding & imploding mercury sphere -->
      <circle cx="0" cy="0" r="0" fill="url(#mercury-grad)" opacity="0">
        <animate attributeName="r" values="0;4;18;36;42;1;0;0" keyTimes="0;0.14;0.30;0.43;0.47;0.50;0.52;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0.55;0.92;0.98;1;0;0;0" keyTimes="0;0.14;0.30;0.43;0.47;0.505;0.52;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </circle>
      <!-- First-person specular glint on mercury surface -->
      <ellipse cx="-8" cy="-10" rx="0" ry="0" fill="#FFFFFF" opacity="0" filter="url(#soft-glint)">
        <animate attributeName="rx" values="0;2;8;12;0;0" keyTimes="0;0.18;0.38;0.46;0.50;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="ry" values="0;1.2;4.5;6.5;0;0" keyTimes="0;0.18;0.38;0.46;0.50;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0.4;0.85;0.95;0;0" keyTimes="0;0.18;0.38;0.46;0.50;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </ellipse>
      <!-- Implosion core flash -->
      <circle cx="0" cy="0" r="0" fill="url(#flash-grad)" opacity="0">
        <animate attributeName="r" values="0;0;4;64;18;0;0" keyTimes="0;0.485;0.495;0.51;0.535;0.56;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.95;0.85;0.2;0;0" keyTimes="0;0.485;0.495;0.51;0.535;0.56;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </circle>
      <!-- 3 Isomorphic Kinetic Water-Like Ripple Waves illuminated by first-person light -->
      <ellipse cx="0" cy="0" rx="0" ry="0" fill="none" stroke="url(#ripple-glint)" stroke-width="1.4" opacity="0">
        <animate attributeName="rx" values="0;0;12;115;210;260;260" keyTimes="0;0.50;0.52;0.66;0.78;0.88;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="ry" values="0;0;6;58;106;132;132" keyTimes="0;0.50;0.52;0.66;0.78;0.88;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.75;0.42;0.14;0;0" keyTimes="0;0.50;0.52;0.66;0.78;0.88;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse cx="0" cy="0" rx="0" ry="0" fill="none" stroke="url(#ripple-glint)" stroke-width="1.0" opacity="0">
        <animate attributeName="rx" values="0;0;8;95;180;235;235" keyTimes="0;0.53;0.55;0.69;0.81;0.91;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="ry" values="0;0;4;48;90;118;118" keyTimes="0;0.53;0.55;0.69;0.81;0.91;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.55;0.30;0.10;0;0" keyTimes="0;0.53;0.55;0.69;0.81;0.91;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse cx="0" cy="0" rx="0" ry="0" fill="none" stroke="url(#ripple-glint)" stroke-width="0.7" opacity="0">
        <animate attributeName="rx" values="0;0;6;75;150;205;205" keyTimes="0;0.56;0.58;0.72;0.84;0.94;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="ry" values="0;0;3;38;76;104;104" keyTimes="0;0.56;0.58;0.72;0.84;0.94;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.38;0.20;0.06;0;0" keyTimes="0;0.56;0.58;0.72;0.84;0.94;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      </ellipse>
    </g>''')

    # 2 Aperiodic falling sky-blue/white comet scratches
    c1_x1, c1_y1 = rng.randint(120, 480), rng.randint(30, 110)
    c1_x2, c1_y2 = c1_x1 + rng.randint(260, 420), c1_y1 + rng.randint(110, 190)
    c2_x1, c2_y1 = rng.randint(1280, 1620), rng.randint(40, 130)
    c2_x2, c2_y2 = c2_x1 - rng.randint(240, 380), c2_y1 + rng.randint(120, 210)

    # Fleeting observer coordinates in deep mist
    obs_x = rng.randint(1450, 1680)
    obs_y = rng.randint(260, 410)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 700" width="100%" role="img" aria-label="Zero Azimuth — Volumetric Darkness and First-Person Glass Refraction">
  <defs>
    <style>
      .z-title {{ font: 300 44px/1.15 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.34em; fill: #F2F6FA; }}
      .z-role {{ font: 400 18.5px/1.6 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.055em; fill: #C8D3DF; }}
      .glass-sheen {{ animation: sheenDrift 31s ease-in-out infinite; }}
      @keyframes sheenDrift {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
    </style>

    <!-- Volumetric Abyssal Darkness + Subtle First-Person Viewer Light Cone -->
    <radialGradient id="void-bg" cx="50%" cy="48%" r="65%">
      <stop offset="0%" stop-color="#090C12"/>
      <stop offset="38%" stop-color="#040508"/>
      <stop offset="78%" stop-color="#010203"/>
      <stop offset="100%" stop-color="#000000"/>
    </radialGradient>

    <!-- First-Person Fresnel Edge Highlight Gradients (Top, Bottom, Vertical Bevels) -->
    <linearGradient id="bevel-top" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.03"/>
      <stop offset="28%" stop-color="#B8D8F8" stop-opacity="0.22"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.72">
        <animate attributeName="offset" values="0.44;0.56;0.44" dur="29s" repeatCount="indefinite"/>
      </stop>
      <stop offset="72%" stop-color="#D6E8FF" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.03"/>
    </linearGradient>

    <linearGradient id="bevel-bottom" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="48%" stop-color="#CFE4FF" stop-opacity="0.34">
        <animate attributeName="offset" values="0.54;0.42;0.54" dur="37s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>

    <linearGradient id="bevel-vert" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.04"/>
      <stop offset="45%" stop-color="#E6F1FF" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>

    <!-- Photorealistic Liquid Mercury Radial Shading -->
    <radialGradient id="mercury-grad" cx="38%" cy="34%" r="62%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="18%" stop-color="#D4DEE8"/>
      <stop offset="46%" stop-color="#586472"/>
      <stop offset="78%" stop-color="#14181F"/>
      <stop offset="100%" stop-color="#020305"/>
    </radialGradient>

    <!-- Implosion Specular Flash -->
    <radialGradient id="flash-grad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="22%" stop-color="#CAE8FF" stop-opacity="0.78"/>
      <stop offset="60%" stop-color="#6DA8E6" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>

    <!-- First-Person Illuminated Kinetic Ripple Crests -->
    <linearGradient id="ripple-glint" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.88"/>
      <stop offset="35%" stop-color="#8FBCE8" stop-opacity="0.22"/>
      <stop offset="68%" stop-color="#080B10" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="#D8EAFF" stop-opacity="0.58"/>
    </linearGradient>

    <!-- Sky-Blue / White Comet Scratch Gradient -->
    <linearGradient id="comet-grad-1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#78C2FF" stop-opacity="0"/>
      <stop offset="68%" stop-color="#A8DBFF" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="comet-grad-2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#78C2FF" stop-opacity="0"/>
      <stop offset="68%" stop-color="#A8DBFF" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
    </linearGradient>

    <!-- Observer Diffused Light-Face Gradient -->
    <radialGradient id="observer-face" cx="50%" cy="46%" r="50%">
      <stop offset="0%" stop-color="#F0F7FF" stop-opacity="0.92"/>
      <stop offset="42%" stop-color="#B9D6F2" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#020305" stop-opacity="0"/>
    </radialGradient>

    <!-- Melted-Polymer Fibrous Smoke Filter -->
    <filter id="fibrous-smoke" x="-15%" y="-15%" width="130%" height="130%">
      <feTurbulence type="fractalNoise" baseFrequency="0.007 0.032" numOctaves="4" seed="{seed % 997}" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="34" xChannelSelector="R" yChannelSelector="G"/>
      <feGaussianBlur stdDeviation="2.4"/>
    </filter>

    <filter id="soft-glint" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.2"/>
    </filter>
    <filter id="mist-blur" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="11"/>
    </filter>
    <clipPath id="frame-clip">
      <rect x="0" y="0" width="1920" height="700" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#frame-clip)">
    <!-- 1. Volumetric Abyssal Space -->
    <rect width="1920" height="700" fill="url(#void-bg)"/>

    <!-- 2. Deep Architectural Glass Planes (Visible Only via First-Person Light Refraction) -->
    <g opacity="0.65">
      <line x1="160" y1="0" x2="290" y2="700" stroke="url(#bevel-vert)" stroke-width="0.9"/>
      <line x1="1760" y1="0" x2="1630" y2="700" stroke="url(#bevel-vert)" stroke-width="0.9"/>
      <line x1="0" y1="126" x2="1920" y2="126" stroke="url(#bevel-top)" stroke-width="0.7" opacity="0.45"/>
      <line x1="0" y1="574" x2="1920" y2="574" stroke="url(#bevel-bottom)" stroke-width="0.7" opacity="0.45"/>
    </g>

    <!-- 3. Ephemeral Presence of Another Observer in Deep Black Mist (0.9s glimpse per 59s cycle) -->
    <g transform="translate({obs_x}, {obs_y})" opacity="0" filter="url(#mist-blur)">
      <!-- Shadowed shoulders emerging from black fog -->
      <path d="M-85,175 C-78,96 -44,64 0,64 C44,64 78,96 85,175 Z" fill="#0B0F17" stroke="#A6C8EB" stroke-opacity="0.16" stroke-width="1.2"/>
      <!-- Light instead of a face -->
      <ellipse cx="0" cy="14" rx="28" ry="37" fill="url(#observer-face)"/>
      <animate attributeName="opacity" values="0;0;0.34;0.08;0;0" keyTimes="0;0.74;0.755;0.768;0.785;1" dur="59s" repeatCount="indefinite"/>
    </g>

    <!-- 4. Liquid Mercury Implosions & Kinetic Ripple Waves -->
{chr(10).join(mercury_blocks)}

    <!-- 5. Photorealistic Falling Sparks / Comet Scratches -->
    <g>
      <line x1="{c1_x1}" y1="{c1_y1}" x2="{c1_x2}" y2="{c1_y2}" stroke="url(#comet-grad-1)" stroke-width="1.35" stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480" opacity="0">
        <animate attributeName="stroke-dashoffset" values="480;480;0;0" keyTimes="0;0.31;0.345;1" dur="29s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.95;0.35;0;0" keyTimes="0;0.31;0.335;0.365;0.39;1" dur="29s" repeatCount="indefinite"/>
      </line>
      <line x1="{c2_x1}" y1="{c2_y1}" x2="{c2_x2}" y2="{c2_y2}" stroke="url(#comet-grad-2)" stroke-width="1.25" stroke-linecap="round" stroke-dasharray="440" stroke-dashoffset="440" opacity="0">
        <animate attributeName="stroke-dashoffset" values="440;440;0;0" keyTimes="0;0.64;0.67;1" dur="47s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;0;0.90;0.30;0;0" keyTimes="0;0.64;0.66;0.688;0.715;1" dur="47s" repeatCount="indefinite"/>
      </line>
    </g>

    <!-- 6. Central Black-Glass Monolith Plate (Razor-Thin Refracted Bevels) -->
    <g class="glass-sheen">
      <rect x="330" y="182" width="1260" height="336" rx="10" fill="#030407" fill-opacity="0.72"/>
      <!-- Top & Bottom Fresnel Refraction Edges -->
      <line x1="340" y1="182.5" x2="1580" y2="182.5" stroke="url(#bevel-top)" stroke-width="1.4"/>
      <line x1="340" y1="517.5" x2="1580" y2="517.5" stroke="url(#bevel-bottom)" stroke-width="1.1"/>
      <!-- Left & Right Fresnel Refraction Edges -->
      <line x1="330.5" y1="192" x2="330.5" y2="508" stroke="url(#bevel-vert)" stroke-width="1.0"/>
      <line x1="1589.5" y1="192" x2="1589.5" y2="508" stroke="url(#bevel-vert)" stroke-width="1.0"/>
      <!-- Inner Micro-Refraction Hairline -->
      <rect x="338" y="190" width="1244" height="320" rx="7" fill="none" stroke="#FFFFFF" stroke-opacity="0.06" stroke-width="0.8"/>

      <text x="960" y="302" text-anchor="middle" class="z-title">ZERO AZIMUTH</text>
      <line x1="760" y1="342" x2="1160" y2="342" stroke="url(#bevel-top)" stroke-width="0.9"/>
      <text x="960" y="392" text-anchor="middle" class="z-role">Onto-architect &amp; First-Principles Systems executor, Quantum Observer,</text>
      <text x="960" y="424" text-anchor="middle" class="z-role">Human life effector, Vis executiva, Movens Facit.</text>
    </g>

    <!-- 7. Fibrous Melted-Polymer Black Smoke Encroaching Gently Over Lower Glass Edge -->
    <g filter="url(#fibrous-smoke)" opacity="0.88">
      <path d="M-60,645 C240,565 440,685 780,585 C1060,505 1380,665 1980,560 L1980,740 L-60,740 Z" fill="#010203" stroke="#C8E0F8" stroke-opacity="0.14" stroke-width="1.2">
        <animateTransform attributeName="transform" type="translate" values="0 0;36 -10;-24 6;0 0" dur="41s" repeatCount="indefinite"/>
      </path>
      <path d="M-40,670 C360,605 640,515 1020,625 C1320,705 1620,575 1960,635 L1960,740 L-40,740 Z" fill="#000000" stroke="#9EC4E8" stroke-opacity="0.09" stroke-width="0.9">
        <animateTransform attributeName="transform" type="translate" values="0 0;-28 8;22 -6;0 0" dur="67s" repeatCount="indefinite"/>
      </path>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1919" height="699" rx="14" fill="none" stroke="url(#bevel-top)" stroke-width="1"/>
</svg>'''


def build_void_divider_svg(seed: int, variant: int) -> str:
    """Thin volumetric black-glass divider with first-person refraction & subtle mercury ripple or spark."""
    rng = random.Random(seed + variant * 101)
    rx = rng.randint(360, 1560)
    sx1 = rng.randint(180, 1100)
    sx2 = sx1 + rng.randint(220, 360)
    dur_r = 31 if variant == 1 else 43
    dur_s = 37 if variant == 1 else 53
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 96" width="100%" role="img" aria-label="Volumetric Dark Glass Divider">
  <defs>
    <linearGradient id="div-bevel-{variant}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="35%" stop-color="#B9D8F7" stop-opacity="0.22"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.72">
        <animate attributeName="offset" values="0.38;0.62;0.38" dur="{dur_r}s" repeatCount="indefinite"/>
      </stop>
      <stop offset="65%" stop-color="#B9D8F7" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="div-spark-{variant}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8FD0FF" stop-opacity="0"/>
      <stop offset="75%" stop-color="#B5E0FF" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
    </linearGradient>
  </defs>
  <rect width="1920" height="96" rx="8" fill="#020305"/>
  <line x1="40" y1="48" x2="1880" y2="48" stroke="url(#div-bevel-{variant})" stroke-width="1.1"/>
  <ellipse cx="{rx}" cy="48" rx="0" ry="0" fill="none" stroke="#DCEEFF" stroke-width="0.9" opacity="0">
    <animate attributeName="rx" values="0;0;12;130;220;220" keyTimes="0;0.40;0.43;0.62;0.80;1" dur="{dur_r}s" repeatCount="indefinite"/>
    <animate attributeName="ry" values="0;0;3;22;36;36" keyTimes="0;0.40;0.43;0.62;0.80;1" dur="{dur_r}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0;0.65;0.24;0;0" keyTimes="0;0.40;0.43;0.62;0.80;1" dur="{dur_r}s" repeatCount="indefinite"/>
  </ellipse>
  <line x1="{sx1}" y1="20" x2="{sx2}" y2="74" stroke="url(#div-spark-{variant})" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400" opacity="0">
    <animate attributeName="stroke-dashoffset" values="400;400;0;0" keyTimes="0;0.55;0.59;1" dur="{dur_s}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0;0.9;0.25;0;0" keyTimes="0;0.55;0.58;0.61;0.64;1" dur="{dur_s}s" repeatCount="indefinite"/>
  </line>
</svg>'''


def build_repo_tile_svg(repo: dict[str, Any], idx: int, seed: int) -> str:
    """
    Photorealistic Black-Glass Repository Tile (920x216):
    - Dark obsidian glass slab with first-person Fresnel bevel refraction
    - Unique historical alchemical vector glyph etched/scratched onto the glass surface
    - Repository name & actual description only (zero explanations of the symbol, zero hype)
    """
    name = repo["name"]
    desc = repo["description"]
    glyph_key = repo["glyph"]
    glyph_path = ALCHEMICAL_GLYPHS[glyph_key]

    # Clean title wrapping if very long repository name
    title_size = 24 if len(name) <= 30 else (19.5 if len(name) <= 46 else 16.5)
    display_name = name if len(name) <= 58 else name[:55] + "…"

    wrapped = textwrap.wrap(desc, width=62)[:3]
    desc_tspans = []
    for line_i, line in enumerate(wrapped):
        dy = 0 if line_i == 0 else 24
        desc_tspans.append(f'<tspan x="34" dy="{dy}">{esc(line)}</tspan>')
    desc_markup = "".join(desc_tspans)

    # Prime-period subtle first-person bevel sheen offset per tile
    primes = [23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    dur = primes[(idx + seed) % len(primes)]
    # Slight light trajectory variation depending on tile column (left vs right of viewer center)
    is_left = (idx % 2 == 0)
    light_cx = "82%" if is_left else "18%"
    bevel_start = "0.62;0.82;0.62" if is_left else "0.18;0.38;0.18"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 216" width="100%" role="img" aria-label="{esc(name)}">
  <defs>
    <style>
      .r-name {{ font: 500 {title_size}px/1.2 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.02em; fill: #F0F5FA; }}
      .r-desc {{ font: 400 15.5px/1.45 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: #9BA7B6; }}
    </style>
    <radialGradient id="glass-body-{idx}" cx="{light_cx}" cy="12%" r="92%">
      <stop offset="0%" stop-color="#111620"/>
      <stop offset="42%" stop-color="#07090E"/>
      <stop offset="100%" stop-color="#020305"/>
    </radialGradient>
    <linearGradient id="tile-top-{idx}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.04"/>
      <stop offset="50%" stop-color="#E4F1FF" stop-opacity="0.68">
        <animate attributeName="offset" values="{bevel_start}" dur="{dur}s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.04"/>
    </linearGradient>
    <linearGradient id="tile-side-{idx}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#E0EEFF" stop-opacity="0.38"/>
      <stop offset="55%" stop-color="#8AB4DC" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="scratch-light-{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="#BBD8F6" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.16"/>
    </linearGradient>
    <clipPath id="tile-clip-{idx}">
      <rect x="0" y="0" width="920" height="216" rx="10"/>
    </clipPath>
  </defs>

  <g clip-path="url(#tile-clip-{idx})">
    <!-- Black Glass Body -->
    <rect width="920" height="216" fill="url(#glass-body-{idx})"/>

    <!-- Subtle Diagonal Optical Refraction Plane -->
    <polygon points="0,0 540,0 380,216 0,216" fill="#FFFFFF" fill-opacity="0.018"/>

    <!-- Etched / Scratched Historical Alchemical Symbol on Black Glass (Right Field) -->
    <g transform="translate(744, 44) scale(1.28)">
      <!-- Engraved dark micro-groove -->
      <path d="{glyph_path}" fill="none" stroke="#000000" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.85" transform="translate(0.9, 1.1)"/>
      <!-- Specular catch-light along scratched glass ridge -->
      <path d="{glyph_path}" fill="none" stroke="url(#scratch-light-{idx})" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Razor-thin inner white micro-glint -->
      <path d="{glyph_path}" fill="none" stroke="#FFFFFF" stroke-width="0.45" stroke-linecap="round" stroke-linejoin="round" opacity="0.52" transform="translate(-0.35, -0.35)"/>
    </g>

    <!-- Subtle vertical refractive divider between text and etched symbol -->
    <line x1="708" y1="26" x2="708" y2="190" stroke="url(#tile-side-{idx})" stroke-width="0.75" opacity="0.55"/>

    <!-- Repository Title & Real Description -->
    <text x="34" y="66" class="r-name">{esc(display_name)}</text>
    <text x="34" y="108" class="r-desc">{desc_markup}</text>

    <!-- Razor-thin Fresnel Glass Bevels -->
    <line x1="10" y1="1" x2="910" y2="1" stroke="url(#tile-top-{idx})" stroke-width="1.35"/>
    <line x1="10" y1="215" x2="910" y2="215" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="0.8"/>
    <line x1="1" y1="10" x2="1" y2="206" stroke="url(#tile-side-{idx})" stroke-width="0.95"/>
    <line x1="919" y1="10" x2="919" y2="206" stroke="url(#tile-side-{idx})" stroke-width="0.95"/>
  </g>
  <rect x="0.5" y="0.5" width="919" height="215" rx="10" fill="none" stroke="#FFFFFF" stroke-opacity="0.10" stroke-width="0.9"/>
</svg>'''


def build_readme(repos: list[dict[str, Any]]) -> str:
    # Build clickable 2-column black-glass tile grid
    tile_rows = []
    for i in range(0, len(repos), 2):
        pair = repos[i : i + 2]
        cells = []
        for r in pair:
            safe_slug = r["name"]
            cells.append(
                f'<a href="{r["url"]}"><img src="./assets/tiles/{safe_slug}.svg" alt="{esc(r["name"])}" width="49.2%" /></a>'
            )
        tile_rows.append(" ".join(cells))
    tiles_block = "\n\n".join(tile_rows)

    return f'''<div align="center">
  <img src="./assets/void-hero.svg" alt="Zero Azimuth" width="100%" />
</div>

<br/>

My name is David, and I am an independent professional. My scope of work and responsibilities are unlimited, as is my area of interest, as one of my primary goals is people, their rights, freedom, future, and quality of life. I am not an activist or a rights fighter. My position is based on strict fact verification, which is why I do not base conclusions on statistical data, as it is very unreliable. When working with data that often contains a significant percentage of uncertainty, accuracy in any calculations can be forgotten. Statistical data is undoubtedly important, but unfortunately, today they are used in all cases, which has created an incredible number of problems. When dealing with people in my work, 100% accuracy is required, because people are the cause, the main center from which everything begins. Therefore, I am aggressive (in the correct sense of the word) towards such phenomena as "human resources," which actually act in the opposite direction. But I can't say I have opponents, enemies, or anyone I would oppose, since, based on the accuracy of my calculations, there are only people in the world, and no one else who could take my opponent's position exists—aliens, reptilians, after all, are the only ones we're talking about. I don't tilt at windmills, so there's no point in fighting and defending human rights; there's every reason to put human rights and freedoms into action. Like absolutely any law, are mechanisms, and legality, justice, and satisfied will are the results these mechanisms produce.

Zero Azimuth is my pseudonym, which I didn't choose. I have no explanation for how I came to use it, but I do have a clear understanding and meaning of this pseudonym as a life guide. I don't claim any rights to the pseudonym because, firstly, it generally applies to existing measurement systems, and secondly, absolutely anyone can accept this concept of a life guide, as I'll explain. Zero Azimuth translates as "True North." Its first use was widespread among sailors to measure the altitude of the North Star. The star's altitude determined latitude, and the star itself served as the physical embodiment of zero azimuth—the absolute north reference point from which all other directions were measured. Having lived with this pseudonym for a certain period of time, I came to appreciate its precise application: focusing on precision and true direction is precisely the same as the choice I made. So anyone can choose to move toward the right direction, and hopelessness simply doesn't exist, except perhaps the lack of will to make a choice.

<br/>

<div align="center">
  <img src="./assets/void-divider-mercury.svg" alt="" width="100%" />
</div>

<br/>

An inquiring mind, which in its essence is everything capable of observing and being observed, upon reaching ontological development, has a probability in which it can close itself off into self-observation, where, upon surpassing the completeness of its own observed state, it has the probability of creating a bifurcation point at which the process of self-observation becomes a point of oversaturation of the structure of selfhood through complication; meanwhile, development closed inward within its own structure no longer develops structurally and qualitatively, but instead oversaturates the point of observation, distorting its own structure and shifting the process into self-destruction, since by oversaturating the structure with semantics, an already full-fledged structure loses its properties, as a result of which it experiences a deficit of its own manifestation, mistakenly striving to compensate for its own erroneous self-sufficiency by parasitizing on the structural constituent of other forms of manifestation. In humans, this process is called egoism. From this it follows that the only true process is shifting the point of observation, upon reaching one's own completeness of understanding the structure, into outward observation—that is, co-participation with other forms observing and existing as observed. In this understanding, all control, possession, dominance, and superiority lose that erroneous understanding of these processes and are nothing other than a pronounced manifestation of a deficient mind with an oversaturated structure of semantic integrity—that is, these processes are not processes in their essence, but rather post-consequences representing a state of inferiority and parasitism, since oversaturating the structure of the integrity of self-observation leads to the degradation of meanings and the distortion of essence.

<br/>

> **Critically important statement. I strongly advise treating all of my publications with equal weight to this statement:**
>
> Every word, every code, and every repo and stated by me constitutes a serious act carrying intent and responsibility. Consequently, I want you to understand the following: full responsibility, in the form of awareness, is placed upon everyone who reads what I state. That is, by reading and comprehending what I say, you will be deemed informed; and just as I bear full responsibility for the veracity of what is stated, this includes the assignment of responsibility for awareness onto the reader.
>
> There is no need to be tense or perceive this as any form of discomfort; I present no threat and am not cornering you into a legal trap. I explain this responsibility of awareness solely in that the matters of which you become aware entail responsibility for the outcomes of inaction and disregard.
>
> In simple terms, whatever you choose to undertake or not undertake constitutes your conscious choice of the corresponding outcome.

<br/>

<div align="center">
  <img src="./assets/void-divider-observer.svg" alt="" width="100%" />
</div>

<br/>

### What is Quantum, and how to Observe

How did the idea emerge that consciousness enters any alternative realities, if there is still no clear understanding of what consciousness is? Here is this understanding:

In the infinite field of all possible probabilities, everything is in a state of chaos; however, as far as we know, even chaos in its structure possesses order. This is perfectly described by the Sierpinski fractal.

In the chaotic field of probabilities, a beginning appears. Probabilities begin to self-organize into order, which subsequently begins to observe itself. Thus consciousness appears, thus the observer appears.

An interest in self-knowledge is born. It has only just appeared and strives to study itself. While observing itself, this observer continues to see the infinite field of all possible probabilities. Having studied itself, a striving for development arises within it. Here consciousness sees the prospect of choosing a probability and projecting it onto itself.

Given that observation during the study of itself has transitioned into the choice of probabilities for development, it has realized that besides itself there exists the choice of all that is possible. By choosing qualitative probabilities, the conscious observer collapses them by means of the wave function into reality — that which is so loved to be called illusion and projection.

In essence, that is exactly how it is. Allowing or not allowing probabilities before making a choice, the observer first projects them in his consciousness. But there is an important point: responsibility appears here, where the conscious observer manifests responsibility by allowing or not allowing that which he collapses into the reality he had previously projected, while understanding the consequences.

He is the first cause, choice, responsibility, and the one who decides to what extent his consequences will be of high quality. I think the essence is already clear, and it is visible how this observer has now completely rejected or forgotten about responsibility, especially forgetting that what he now sees is the result of the self he has forgotten himself to be.

Here also appears the important role of faith, as nothing other than the instrument of the creator which allows choosing what will be next. If one looks around, one can logically arrive at the understanding that everything occurring is forgotten responsibility for the future. All around there is only the observer who has begun simply to look, and this is a huge difference between processes in comparison with observation.

The origin of the word proceeds from “to uphold/keep watch over,” as with the guardians of the law or the observance of agreements. This critically differs from simply looking. The word means an act, an action. In order to uphold something, an action is required that will leave the fact of correspondence to this reality. **Observe Human.**

<br/>

<div align="center">

{tiles_block}

</div>

<br/>

<div align="center">
  <a href="https://orcid.org/0009-0001-2102-3821">ORCID 0009-0001-2102-3821</a> &nbsp;·&nbsp;
  <a href="https://doi.org/10.5281/zenodo.22057113">DOI 10.5281/zenodo.22057113</a> &nbsp;·&nbsp;
  <a href="https://zeroisthe.one">zeroisthe.one</a> &nbsp;·&nbsp;
  <a href="https://www.youtube.com/@ZeroAzimuthVivifactor">YouTube</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/zeroazimuthvivifactor">LinkedIn</a>
</div>
'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Daothecreator volumetric black-glass profile SVGs and README.")
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()

    root = args.out_dir.resolve()
    assets_dir = root / "assets"
    tiles_dir = assets_dir / "tiles"
    tiles_dir.mkdir(parents=True, exist_ok=True)

    snapshot = json.loads((root / "data" / "repos_snapshot.json").read_text(encoding="utf-8"))
    repos = snapshot["repositories"]
    seed = compute_seed(args.seed)

    # Generate volumetric hero & dividers
    core_svgs = {
        "void-hero.svg": build_void_hero_svg(seed),
        "void-divider-mercury.svg": build_void_divider_svg(seed, 1),
        "void-divider-observer.svg": build_void_divider_svg(seed, 2),
    }
    for name, content in core_svgs.items():
        if args.verify:
            ET.fromstring(content)
        (assets_dir / name).write_text(content, encoding="utf-8")

    # Generate all 32 black-glass repository tiles with etched alchemical symbols
    for idx, repo in enumerate(repos):
        tile_svg = build_repo_tile_svg(repo, idx, seed)
        if args.verify:
            ET.fromstring(tile_svg)
        (tiles_dir / f"{repo['name']}.svg").write_text(tile_svg, encoding="utf-8")

    # Write exact README.md
    (root / "README.md").write_text(build_readme(repos), encoding="utf-8")

    print(f"Generated 3 volumetric SVGs + {len(repos)} etched black-glass tiles | seed={seed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
