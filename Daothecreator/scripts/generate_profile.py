#!/usr/bin/env python3
"""
Daothecreator — Seamless Full-Height Volumetric Black-Glass GitHub Profile Generator.
Pure Python 3 stdlib. Renders ALL 5 verbatim text sections as seamless stacked 4K
SMIL+CSS volumetric black-glass SVG scenes (100% GitHub Camo compatible, zero
feDisplacementMap/feTurbulence artifacts) + 32 clickable black-glass repository tiles
with etched historical alchemical vector glyphs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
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
# =============================================================================
ALCHEMICAL_GLYPHS: dict[str, str] = {
    "quintessence": "M50,12 A38,38 0 1,0 50,88 A38,38 0 1,0 50,12 M50,14 L82,69 L18,69 Z M34,39 L66,39 L66,69 L34,69 Z M50,45 A9,9 0 1,0 50,63 A9,9 0 1,0 50,45",
    "black_sulfur": "M24,24 L76,24 L50,62 Z M50,62 L50,88 M36,72 L64,72 M39,81 L61,81",
    "salt": "M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M18,50 L82,50",
    "sulfur": "M50,14 L76,56 L24,56 Z M50,56 L50,88 M35,72 L65,72",
    "alembic": "M34,82 L34,54 C34,36 42,26 50,26 C58,26 66,36 66,54 L66,82 Z M44,27 C52,18 68,20 82,42 M30,82 L70,82",
    "sol": "M50,16 A34,34 0 1,0 50,84 A34,34 0 1,0 50,16 M50,46 A4,4 0 1,0 50,54 A4,4 0 1,0 50,46",
    "antimony": "M50,42 A22,22 0 1,0 50,86 A22,22 0 1,0 50,42 M50,14 L50,42 M36,26 L64,26",
    "air": "M50,16 L82,78 L18,78 Z M26,44 L74,44",
    "mars": "M42,38 A22,22 0 1,0 42,82 A22,22 0 1,0 42,38 M57,44 L80,21 M62,21 L80,21 L80,39",
    "mercury": "M35,16 C35,28 65,28 65,16 M50,30 A17,17 0 1,0 50,64 A17,17 0 1,0 50,30 M50,64 L50,88 M37,76 L63,76",
    "sublimation": "M18,74 L82,74 M18,58 L36,58 A14,14 0 0,1 64,58 L82,58 M50,24 L50,44 M42,32 L50,24 L58,32",
    "arsenic": "M18,62 L40,26 L62,62 Z M38,62 L60,26 L82,62 Z M14,62 L86,62",
    "fire": "M50,16 L83,78 L17,78 Z",
    "water": "M17,22 L83,22 L50,84 Z",
    "luna": "M62,18 A32,32 0 1,0 62,82 A24,28 0 1,1 62,18 Z",
    "spirit_wine": "M28,24 L50,76 L72,24 M26,48 L74,48 M50,16 L50,86",
    "platinum": "M36,24 A24,24 0 1,0 36,76 A17,21 0 1,1 36,24 M64,28 A22,22 0 1,0 64,72 A22,22 0 1,0 64,28 M64,47 A3,3 0 1,0 64,53 A3,3 0 1,0 64,47",
    "venus": "M50,16 A22,22 0 1,0 50,60 A22,22 0 1,0 50,16 M50,60 L50,88 M36,74 L64,74",
    "aether": "M50,14 L61,82 L20,38 L80,38 L39,82 Z",
    "nitre": "M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M50,18 L50,82",
    "bismuth": "M34,20 C34,36 66,36 66,20 M50,36 A20,20 0 1,0 50,76 A20,20 0 1,0 50,36 M32,84 L68,84",
    "jupiter": "M26,34 C26,18 48,18 48,34 C48,48 34,56 26,64 L76,64 M62,24 L62,86",
    "lodestone": "M28,78 L28,42 A22,22 0 0,1 72,42 L72,78 M20,78 L36,78 M64,78 L80,78 M50,32 L50,66",
    "saturn": "M34,16 L34,74 M22,28 L46,28 M34,46 C48,34 68,40 66,58 C64,70 54,78 68,84",
    "vitriol": "M50,20 A30,30 0 1,0 50,80 A30,30 0 1,0 50,20 M50,20 L50,80 M20,50 L80,50 M20,20 L20,80 M80,20 L80,80",
    "caput_mortuum": "M50,18 A30,30 0 1,0 50,78 A30,30 0 1,0 50,18 M38,42 A4,4 0 1,0 38,50 A4,4 0 1,0 38,42 M62,42 A4,4 0 1,0 62,50 A4,4 0 1,0 62,42 M50,58 A4,4 0 1,0 50,66 A4,4 0 1,0 50,58",
    "earth": "M18,22 L82,22 L50,84 Z M26,56 L74,56",
    "sal_ammoniac": "M50,14 L50,86 M14,50 L86,50 M24,24 L76,76 M76,24 L24,76",
    "cinnabar": "M50,16 L50,84 M28,32 C28,20 72,20 72,32 C72,44 28,44 28,56 C28,68 72,68 72,56 M34,74 L66,74",
    "phosphorus": "M50,14 L76,52 L24,52 Z M50,52 L50,86 M34,64 L66,64 M34,76 L66,76",
    "amalgam": "M22,68 C22,42 38,24 50,24 C62,24 78,42 78,68 M34,68 C34,50 42,38 50,38 C58,38 66,50 66,68 M22,76 L78,76",
    "calcination": "M50,22 A26,26 0 1,0 50,74 A26,26 0 1,0 50,22 M50,12 L50,86 M22,48 L12,48 M78,48 L88,48",
}

# =============================================================================
# VERBATIM USER TEXTS (EXACT, ZERO ADDITIONS)
# =============================================================================
TEXT_DAVID = [
    'My name is David, and I am an independent professional. My scope of work and responsibilities are unlimited, as is my area of interest, as one of my primary goals is people, their rights, freedom, future, and quality of life. I am not an activist or a rights fighter. My position is based on strict fact verification, which is why I do not base conclusions on statistical data, as it is very unreliable. When working with data that often contains a significant percentage of uncertainty, accuracy in any calculations can be forgotten. Statistical data is undoubtedly important, but unfortunately, today they are used in all cases, which has created an incredible number of problems. When dealing with people in my work, 100% accuracy is required, because people are the cause, the main center from which everything begins. Therefore, I am aggressive (in the correct sense of the word) towards such phenomena as "human resources," which actually act in the opposite direction. But I can\'t say I have opponents, enemies, or anyone I would oppose, since, based on the accuracy of my calculations, there are only people in the world, and no one else who could take my opponent\'s position exists—aliens, reptilians, after all, are the only ones we\'re talking about. I don\'t tilt at windmills, so there\'s no point in fighting and defending human rights; there\'s every reason to put human rights and freedoms into action. Like absolutely any law, are mechanisms, and legality, justice, and satisfied will are the results these mechanisms produce.',
    'Zero Azimuth is my pseudonym, which I didn\'t choose. I have no explanation for how I came to use it, but I do have a clear understanding and meaning of this pseudonym as a life guide. I don\'t claim any rights to the pseudonym because, firstly, it generally applies to existing measurement systems, and secondly, absolutely anyone can accept this concept of a life guide, as I\'ll explain. Zero Azimuth translates as "True North." Its first use was widespread among sailors to measure the altitude of the North Star. The star\'s altitude determined latitude, and the star itself served as the physical embodiment of zero azimuth—the absolute north reference point from which all other directions were measured. Having lived with this pseudonym for a certain period of time, I came to appreciate its precise application: focusing on precision and true direction is precisely the same as the choice I made. So anyone can choose to move toward the right direction, and hopelessness simply doesn\'t exist, except perhaps the lack of will to make a choice.',
]

TEXT_INQUIRING = [
    'An inquiring mind, which in its essence is everything capable of observing and being observed, upon reaching ontological development, has a probability in which it can close itself off into self-observation, where, upon surpassing the completeness of its own observed state, it has the probability of creating a bifurcation point at which the process of self-observation becomes a point of oversaturation of the structure of selfhood through complication; meanwhile, development closed inward within its own structure no longer develops structurally and qualitatively, but instead oversaturates the point of observation, distorting its own structure and shifting the process into self-destruction, since by oversaturating the structure with semantics, an already full-fledged structure loses its properties, as a result of which it experiences a deficit of its own manifestation, mistakenly striving to compensate for its own erroneous self-sufficiency by parasitizing on the structural constituent of other forms of manifestation. In humans, this process is called egoism. From this it follows that the only true process is shifting the point of observation, upon reaching one\'s own completeness of understanding the structure, into outward observation—that is, co-participation with other forms observing and existing as observed. In this understanding, all control, possession, dominance, and superiority lose that erroneous understanding of these processes and are nothing other than a pronounced manifestation of a deficient mind with an oversaturated structure of semantic integrity—that is, these processes are not processes in their essence, but rather post-consequences representing a state of inferiority and parasitism, since oversaturating the structure of the integrity of self-observation leads to the degradation of meanings and the distortion of essence.',
]

TEXT_STATEMENT = [
    'Critically important statement. I strongly advise treating all of my publications with equal weight to this statement:',
    'Every word, every code, and every repo and stated by me constitutes a serious act carrying intent and responsibility. Consequently, I want you to understand the following: full responsibility, in the form of awareness, is placed upon everyone who reads what I state. That is, by reading and comprehending what I say, you will be deemed informed; and just as I bear full responsibility for the veracity of what is stated, this includes the assignment of responsibility for awareness onto the reader.',
    'There is no need to be tense or perceive this as any form of discomfort; I present no threat and am not cornering you into a legal trap. I explain this responsibility of awareness solely in that the matters of which you become aware entail responsibility for the outcomes of inaction and disregard.',
    'In simple terms, whatever you choose to undertake or not undertake constitutes your conscious choice of the corresponding outcome.',
]

TEXT_QUANTUM = [
    'How did the idea emerge that consciousness enters any alternative realities, if there is still no clear understanding of what consciousness is? Here is this understanding:',
    'In the infinite field of all possible probabilities, everything is in a state of chaos; however, as far as we know, even chaos in its structure possesses order. This is perfectly described by the Sierpinski fractal.',
    'In the chaotic field of probabilities, a beginning appears. Probabilities begin to self-organize into order, which subsequently begins to observe itself. Thus consciousness appears, thus the observer appears.',
    'An interest in self-knowledge is born. It has only just appeared and strives to study itself. While observing itself, this observer continues to see the infinite field of all possible probabilities. Having studied itself, a striving for development arises within it. Here consciousness sees the prospect of choosing a probability and projecting it onto itself.',
    'Given that observation during the study of itself has transitioned into the choice of probabilities for development, it has realized that besides itself there exists the choice of all that is possible. By choosing qualitative probabilities, the conscious observer collapses them by means of the wave function into reality — that which is so loved to be called illusion and projection.',
    'In essence, that is exactly how it is. Allowing or not allowing probabilities before making a choice, the observer first projects them in his consciousness. But there is an important point: responsibility appears here, where the conscious observer manifests responsibility by allowing or not allowing that which he collapses into the reality he had previously projected, while understanding the consequences.',
    'He is the first cause, choice, responsibility, and the one who decides to what extent his consequences will be of high quality. I think the essence is already clear, and it is visible how this observer has now completely rejected or forgotten about responsibility, especially forgetting that what he now sees is the result of the self he has forgotten himself to be.',
    'Here also appears the important role of faith, as nothing other than the instrument of the creator which allows choosing what will be next. If one looks around, one can logically arrive at the understanding that everything occurring is forgotten responsibility for the future. All around there is only the observer who has begun simply to look, and this is a huge difference between processes in comparison with observation.',
    'The origin of the word proceeds from “to uphold/keep watch over,” as with the guardians of the law or the observance of agreements. This critically differs from simply looking. The word means an act, an action. In order to uphold something, an action is required that will leave the fact of correspondence to this reality. Observe Human.',
]


def compute_seed(explicit_seed: int | None = None) -> int:
    if explicit_seed is not None:
        return explicit_seed
    now = dt.datetime.now(dt.timezone.utc)
    slot = now.hour // 6
    digest = hashlib.sha256(f"void-v3-{now.strftime('%Y-%m-%d')}-Q{slot}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16)


def shared_defs(scene_id: str, light_dur: int) -> str:
    """100% Camo-safe SVG defs (no feDisplacementMap/feTurbulence; pure specular gradients + feGaussianBlur)."""
    return f'''  <defs>
    <radialGradient id="void-bg-{scene_id}" cx="50%" cy="46%" r="68%">
      <stop offset="0%" stop-color="#090D14"/>
      <stop offset="42%" stop-color="#030508"/>
      <stop offset="82%" stop-color="#010203"/>
      <stop offset="100%" stop-color="#010203"/>
    </radialGradient>

    <radialGradient id="pane-fill-{scene_id}" cx="50%" cy="0%" r="96%">
      <stop offset="0%" stop-color="#101520" stop-opacity="0.78"/>
      <stop offset="48%" stop-color="#06080D" stop-opacity="0.86"/>
      <stop offset="100%" stop-color="#020305" stop-opacity="0.92"/>
    </radialGradient>

    <linearGradient id="bevel-top-{scene_id}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.03"/>
      <stop offset="28%" stop-color="#B6D7F8" stop-opacity="0.24"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.82">
        <animate attributeName="offset" values="0.34;0.66;0.34" dur="{light_dur}s" repeatCount="indefinite"/>
      </stop>
      <stop offset="72%" stop-color="#CBE4FF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.03"/>
    </linearGradient>

    <linearGradient id="bevel-bot-{scene_id}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="50%" stop-color="#C8E1FC" stop-opacity="0.36">
        <animate attributeName="offset" values="0.62;0.38;0.62" dur="{light_dur + 8}s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>

    <linearGradient id="bevel-vert-{scene_id}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.05"/>
      <stop offset="44%" stop-color="#E4F1FF" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.03"/>
    </linearGradient>

    <radialGradient id="mercury-{scene_id}" cx="36%" cy="32%" r="64%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="16%" stop-color="#D7E3F0"/>
      <stop offset="45%" stop-color="#566474"/>
      <stop offset="78%" stop-color="#11161E"/>
      <stop offset="100%" stop-color="#010203"/>
    </radialGradient>

    <radialGradient id="flash-{scene_id}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="24%" stop-color="#C2E6FF" stop-opacity="0.82"/>
      <stop offset="62%" stop-color="#69A8E8" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="ripple-{scene_id}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="34%" stop-color="#90BEEA" stop-opacity="0.24"/>
      <stop offset="66%" stop-color="#04060A" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="#DAEFFF" stop-opacity="0.62"/>
    </linearGradient>

    <linearGradient id="comet-{scene_id}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#76C2FF" stop-opacity="0"/>
      <stop offset="68%" stop-color="#A8DBFF" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
    </linearGradient>

    <radialGradient id="obs-face-{scene_id}" cx="50%" cy="45%" r="50%">
      <stop offset="0%" stop-color="#F2F8FF" stop-opacity="0.95"/>
      <stop offset="42%" stop-color="#B6D6F6" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#010203" stop-opacity="0"/>
    </radialGradient>

    <filter id="smoke-blur-{scene_id}" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="5.5"/>
    </filter>
    <filter id="mist-blur-{scene_id}" x="-35%" y="-35%" width="170%" height="170%">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>'''


def mercury_markup(scene_id: str, mx: int, my: int, dur: int, begin: int, max_r: int = 38) -> str:
    return f'''  <g transform="translate({mx}, {my})">
    <circle cx="0" cy="0" r="0" fill="url(#mercury-{scene_id})" opacity="0">
      <animate attributeName="r" values="0;5;18;{max_r};{max_r + 4};1;0;0" keyTimes="0;0.14;0.30;0.43;0.47;0.50;0.52;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0.6;0.94;1;1;0;0;0" keyTimes="0;0.14;0.30;0.43;0.47;0.505;0.52;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </circle>
    <circle cx="0" cy="0" r="0" fill="url(#flash-{scene_id})" opacity="0">
      <animate attributeName="r" values="0;0;5;68;18;0;0" keyTimes="0;0.485;0.495;0.512;0.54;0.57;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;1;0.88;0.2;0;0" keyTimes="0;0.485;0.495;0.512;0.54;0.57;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </circle>
    <ellipse cx="0" cy="0" rx="0" ry="0" fill="none" stroke="url(#ripple-{scene_id})" stroke-width="1.5" opacity="0">
      <animate attributeName="rx" values="0;0;14;125;225;275;275" keyTimes="0;0.50;0.52;0.66;0.78;0.89;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="ry" values="0;0;7;64;114;140;140" keyTimes="0;0.50;0.52;0.66;0.78;0.89;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;0.82;0.45;0.14;0;0" keyTimes="0;0.50;0.52;0.66;0.78;0.89;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="0" cy="0" rx="0" ry="0" fill="none" stroke="url(#ripple-{scene_id})" stroke-width="1.05" opacity="0">
      <animate attributeName="rx" values="0;0;10;100;190;245;245" keyTimes="0;0.53;0.55;0.69;0.81;0.92;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="ry" values="0;0;5;51;96;124;124" keyTimes="0;0.53;0.55;0.69;0.81;0.92;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;0.60;0.30;0.09;0;0" keyTimes="0;0.53;0.55;0.69;0.81;0.92;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </ellipse>
  </g>'''


def comet_markup(scene_id: str, x1: int, y1: int, x2: int, y2: int, dur: int, begin: int) -> str:
    return f'''  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="url(#comet-{scene_id})" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520" opacity="0">
    <animate attributeName="stroke-dashoffset" values="520;520;0;0" keyTimes="0;0.34;0.375;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0;0.96;0.32;0;0" keyTimes="0;0.34;0.365;0.395;0.42;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
  </line>'''


def observer_markup(scene_id: str, ox: int, oy: int, dur: int, begin: int) -> str:
    return f'''  <g transform="translate({ox}, {oy})" opacity="0" filter="url(#mist-blur-{scene_id})">
    <path d="M-80,165 C-72,92 -40,60 0,60 C40,60 72,92 80,165 Z" fill="#0B1018" stroke="#A6C8EB" stroke-opacity="0.22" stroke-width="1.2"/>
    <ellipse cx="0" cy="14" rx="28" ry="37" fill="url(#obs-face-{scene_id})"/>
    <animate attributeName="opacity" values="0;0;0.38;0.09;0;0" keyTimes="0;0.70;0.716;0.73;0.748;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
  </g>'''


def fibrous_smoke_markup(scene_id: str, side: str, y_center: int, dur: int) -> str:
    """Camo-safe pure vector fibrous melted-polymer black smoke creeping across glass bevel."""
    if side == "left":
        d1 = f"M-40,{y_center - 50} C90,{y_center - 80} 170,{y_center - 15} 300,{y_center - 30} C210,{y_center + 10} 110,{y_center + 55} -40,{y_center + 40} Z"
        d2 = f"M-40,{y_center - 40} C110,{y_center - 20} 195,{y_center - 65} 330,{y_center - 10} C220,{y_center + 35} 120,{y_center + 20} -40,{y_center + 55} Z"
    else:
        d1 = f"M1960,{y_center - 45} C1820,{y_center - 75} 1740,{y_center - 10} 1610,{y_center - 25} C1710,{y_center + 15} 1810,{y_center + 50} 1960,{y_center + 35} Z"
        d2 = f"M1960,{y_center - 35} C1800,{y_center - 15} 1715,{y_center - 60} 1580,{y_center - 5} C1690,{y_center + 30} 1790,{y_center + 25} 1960,{y_center + 50} Z"
    return f'''  <g filter="url(#smoke-blur-{scene_id})" opacity="0.88">
    <path d="{d1}" fill="#010203" stroke="#BCD8F6" stroke-opacity="0.16" stroke-width="1.2">
      <animate attributeName="d" values="{d1};{d2};{d1}" dur="{dur}s" repeatCount="indefinite"/>
    </path>
  </g>'''


def build_hero_scene(seed: int) -> str:
    rng = random.Random(seed)
    h = 560
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 {h}" width="100%" role="img" aria-label="Zero Azimuth">
{shared_defs("s1", 29)}
  <style>
    .hero-t {{ font: 300 48px/1.1 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.36em; fill: #F5F9FD; }}
    .hero-r {{ font: 400 20px/1.6 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.045em; fill: #C6D2DF; }}
  </style>
  <rect width="1920" height="{h}" fill="url(#void-bg-s1)"/>
  <!-- Continuous vertical architectural glass columns -->
  <line x1="150" y1="0" x2="150" y2="{h}" stroke="url(#bevel-vert-s1)" stroke-width="0.8" opacity="0.45"/>
  <line x1="1770" y1="0" x2="1770" y2="{h}" stroke="url(#bevel-vert-s1)" stroke-width="0.8" opacity="0.45"/>

{observer_markup("s1", rng.randint(1540, 1700), rng.randint(180, 310), 59, 4)}
{mercury_markup("s1", rng.randint(190, 310), rng.randint(140, 260), 23, 0, 38)}
{mercury_markup("s1", rng.randint(1590, 1730), rng.randint(340, 460), 37, 9, 34)}
{comet_markup("s1", 120, 48, 490, 210, 31, 3)}
{comet_markup("s1", 1740, 56, 1390, 230, 47, 14)}

  <!-- Central Black-Glass Monolith -->
  <g>
    <rect x="240" y="110" width="1440" height="340" rx="12" fill="url(#pane-fill-s1)"/>
    <line x1="252" y1="110.5" x2="1668" y2="110.5" stroke="url(#bevel-top-s1)" stroke-width="1.5"/>
    <line x1="252" y1="449.5" x2="1668" y2="449.5" stroke="url(#bevel-bot-s1)" stroke-width="1.1"/>
    <line x1="240.5" y1="122" x2="240.5" y2="438" stroke="url(#bevel-vert-s1)" stroke-width="1.0"/>
    <line x1="1679.5" y1="122" x2="1679.5" y2="438" stroke="url(#bevel-vert-s1)" stroke-width="1.0"/>
    <rect x="249" y="119" width="1422" height="322" rx="8" fill="none" stroke="#FFFFFF" stroke-opacity="0.06" stroke-width="0.8"/>

    <text x="960" y="236" text-anchor="middle" class="hero-t">ZERO AZIMUTH</text>
    <line x1="740" y1="276" x2="1180" y2="276" stroke="url(#bevel-top-s1)" stroke-width="1.0"/>
    <text x="960" y="330" text-anchor="middle" class="hero-r">Onto-architect &amp; First-Principles Systems executor, Quantum Observer,</text>
    <text x="960" y="364" text-anchor="middle" class="hero-r">Human life effector, Vis executiva, Movens Facit.</text>
  </g>

{fibrous_smoke_markup("s1", "left", 420, 41)}
{fibrous_smoke_markup("s1", "right", 145, 53)}
</svg>'''


def build_text_scene(
    scene_id: str,
    seed: int,
    paragraphs: list[str],
    title: str | None = None,
    elevated: bool = False,
    bold_first_para: bool = False,
    with_observer: bool = False,
) -> str:
    """
    Renders verbatim English prose inside a seamless 1920px volumetric black-glass SVG
    with exact mathematical height calculation (zero clipping, zero overflow).
    """
    rng = random.Random(seed + hash(scene_id) % 10000)
    wrap_chars = 94
    line_h = 36
    para_gap = 22
    pad_top = 56
    pad_bot = 54
    outer_pad_y = 34

    # Pre-wrap all lines and compute exact pane height
    wrapped_blocks: list[tuple[str, list[str]]] = []
    if title:
        wrapped_blocks.append(("title", [title]))
    for idx, p in enumerate(paragraphs):
        kind = "lead" if (bold_first_para and idx == 0) else "body"
        lines = textwrap.wrap(p, width=wrap_chars)
        wrapped_blocks.append((kind, lines))

    y_cursor = pad_top
    text_elements = []
    pane_x = 240
    pane_w = 1440
    text_x = pane_x + 58

    for b_idx, (kind, lines) in enumerate(wrapped_blocks):
        if kind == "title":
            text_elements.append(f'    <text x="{text_x}" y="{outer_pad_y + y_cursor}" class="s-title">{esc(lines[0])}</text>')
            y_cursor += 48
        else:
            cls = "s-lead" if kind == "lead" else "s-body"
            for ln in lines:
                # Highlight final "Observe Human." cleanly if present
                if ln.endswith("Observe Human."):
                    prefix = ln[: -len("Observe Human.")]
                    text_elements.append(
                        f'    <text x="{text_x}" y="{outer_pad_y + y_cursor}" class="{cls}">{esc(prefix)}<tspan class="s-strong">Observe Human.</tspan></text>'
                    )
                else:
                    text_elements.append(f'    <text x="{text_x}" y="{outer_pad_y + y_cursor}" class="{cls}">{esc(ln)}</text>')
                y_cursor += line_h
            if b_idx < len(wrapped_blocks) - 1:
                y_cursor += para_gap

    pane_h = y_cursor - line_h + pad_bot + 16
    total_h = pane_h + outer_pad_y * 2

    # Background phenomena placed in the deep peripheral void around the glass pane
    mx1 = rng.randint(85, 195)
    my1 = rng.randint(int(total_h * 0.22), int(total_h * 0.72))
    mx2 = rng.randint(1725, 1835)
    my2 = rng.randint(int(total_h * 0.28), int(total_h * 0.78))

    extra_bg = []
    extra_bg.append(mercury_markup(scene_id, mx1, my1, rng.choice([29, 37, 43]), rng.randint(0, 8), 32))
    if total_h > 620:
        extra_bg.append(mercury_markup(scene_id, mx2, my2, rng.choice([41, 53, 61]), rng.randint(6, 15), 34))
    extra_bg.append(comet_markup(scene_id, 1780, 40, 1460, min(total_h - 40, 260), rng.choice([31, 47, 59]), rng.randint(2, 12)))
    if with_observer:
        extra_bg.append(observer_markup(scene_id, rng.randint(105, 190), int(total_h * 0.5), 67, 11))

    border_extra = (
        f'<rect x="{pane_x + 8}" y="{outer_pad_y + 8}" width="{pane_w - 16}" height="{pane_h - 16}" rx="8" fill="none" stroke="#CFE6FF" stroke-opacity="0.16" stroke-width="1.0"/>'
        if elevated
        else f'<rect x="{pane_x + 8}" y="{outer_pad_y + 8}" width="{pane_w - 16}" height="{pane_h - 16}" rx="8" fill="none" stroke="#FFFFFF" stroke-opacity="0.05" stroke-width="0.8"/>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 {total_h}" width="100%" role="img" aria-label="Zero Azimuth Section {scene_id}">
{shared_defs(scene_id, rng.choice([31, 37, 41, 43]))}
  <style>
    .s-title {{ font: 500 28px/1.25 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.05em; fill: #F4F8FC; }}
    .s-lead {{ font: 500 22.5px/1.55 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: #F2F7FC; }}
    .s-body {{ font: 400 22px/1.55 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: #CBD5E1; }}
    .s-strong {{ font-weight: 600; fill: #FFFFFF; }}
  </style>

  <rect width="1920" height="{total_h}" fill="#010203"/>
  <rect width="1920" height="{total_h}" fill="url(#void-bg-{scene_id})" opacity="0.65"/>
  <!-- Continuous architectural glass vertical rails -->
  <line x1="150" y1="0" x2="150" y2="{total_h}" stroke="url(#bevel-vert-{scene_id})" stroke-width="0.8" opacity="0.45"/>
  <line x1="1770" y1="0" x2="1770" y2="{total_h}" stroke="url(#bevel-vert-{scene_id})" stroke-width="0.8" opacity="0.45"/>

{chr(10).join(extra_bg)}

  <!-- Black-Glass Architectural Pane -->
  <g>
    <rect x="{pane_x}" y="{outer_pad_y}" width="{pane_w}" height="{pane_h}" rx="12" fill="url(#pane-fill-{scene_id})"/>
    <line x1="{pane_x + 12}" y1="{outer_pad_y + 0.5}" x2="{pane_x + pane_w - 12}" y2="{outer_pad_y + 0.5}" stroke="url(#bevel-top-{scene_id})" stroke-width="{1.8 if elevated else 1.35}"/>
    <line x1="{pane_x + 12}" y1="{outer_pad_y + pane_h - 0.5}" x2="{pane_x + pane_w - 12}" y2="{outer_pad_y + pane_h - 0.5}" stroke="url(#bevel-bot-{scene_id})" stroke-width="1.05"/>
    <line x1="{pane_x + 0.5}" y1="{outer_pad_y + 12}" x2="{pane_x + 0.5}" y2="{outer_pad_y + pane_h - 12}" stroke="url(#bevel-vert-{scene_id})" stroke-width="1.0"/>
    <line x1="{pane_x + pane_w - 0.5}" y1="{outer_pad_y + 12}" x2="{pane_x + pane_w - 0.5}" y2="{outer_pad_y + pane_h - 12}" stroke="url(#bevel-vert-{scene_id})" stroke-width="1.0"/>
    {border_extra}

{chr(10).join(text_elements)}
  </g>

{fibrous_smoke_markup(scene_id, "left" if rng.random() < 0.5 else "right", int(total_h * 0.72), rng.choice([43, 53, 61]))}
</svg>'''


def build_repo_tile_svg(repo: dict[str, Any], idx: int, seed: int) -> str:
    name = repo["name"]
    desc = repo["description"]
    glyph_path = ALCHEMICAL_GLYPHS[repo["glyph"]]

    title_size = 24 if len(name) <= 30 else (19.5 if len(name) <= 46 else 16.5)
    display_name = name if len(name) <= 58 else name[:55] + "…"
    wrapped = textwrap.wrap(desc, width=60)[:3]
    desc_tspans = "".join(
        f'<tspan x="34" dy="{0 if i == 0 else 24}">{esc(line)}</tspan>'
        for i, line in enumerate(wrapped)
    )

    primes = [23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    dur = primes[(idx + seed) % len(primes)]
    is_left = (idx % 2 == 0)
    light_cx = "84%" if is_left else "16%"
    bevel_vals = "0.60;0.84;0.60" if is_left else "0.16;0.40;0.16"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 216" width="100%" role="img" aria-label="{esc(name)}">
  <defs>
    <style>
      .r-name {{ font: 500 {title_size}px/1.2 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; letter-spacing: 0.02em; fill: #F2F6FB; }}
      .r-desc {{ font: 400 15.5px/1.45 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: #9AA7B6; }}
    </style>
    <radialGradient id="gb-{idx}" cx="{light_cx}" cy="10%" r="92%">
      <stop offset="0%" stop-color="#121824"/>
      <stop offset="44%" stop-color="#06090E"/>
      <stop offset="100%" stop-color="#010203"/>
    </radialGradient>
    <linearGradient id="tt-{idx}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.04"/>
      <stop offset="50%" stop-color="#E6F2FF" stop-opacity="0.76">
        <animate attributeName="offset" values="{bevel_vals}" dur="{dur}s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.04"/>
    </linearGradient>
    <linearGradient id="ts-{idx}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#E0EEFF" stop-opacity="0.42"/>
      <stop offset="55%" stop-color="#8AB4DC" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="sc-{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.78"/>
      <stop offset="52%" stop-color="#BBD8F6" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.18"/>
    </linearGradient>
    <clipPath id="tc-{idx}"><rect x="0" y="0" width="920" height="216" rx="10"/></clipPath>
  </defs>
  <g clip-path="url(#tc-{idx})">
    <rect width="920" height="216" fill="url(#gb-{idx})"/>
    <polygon points="0,0 540,0 380,216 0,216" fill="#FFFFFF" fill-opacity="0.02"/>
    <g transform="translate(744, 44) scale(1.28)">
      <path d="{glyph_path}" fill="none" stroke="#000000" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.88" transform="translate(0.9, 1.1)"/>
      <path d="{glyph_path}" fill="none" stroke="url(#sc-{idx})" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="{glyph_path}" fill="none" stroke="#FFFFFF" stroke-width="0.45" stroke-linecap="round" stroke-linejoin="round" opacity="0.56" transform="translate(-0.35, -0.35)"/>
    </g>
    <line x1="708" y1="26" x2="708" y2="190" stroke="url(#ts-{idx})" stroke-width="0.75" opacity="0.55"/>
    <text x="34" y="66" class="r-name">{esc(display_name)}</text>
    <text x="34" y="108" class="r-desc">{desc_tspans}</text>
    <line x1="10" y1="1" x2="910" y2="1" stroke="url(#tt-{idx})" stroke-width="1.4"/>
    <line x1="10" y1="215" x2="910" y2="215" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="0.8"/>
    <line x1="1" y1="10" x2="1" y2="206" stroke="url(#ts-{idx})" stroke-width="0.95"/>
    <line x1="919" y1="10" x2="919" y2="206" stroke="url(#ts-{idx})" stroke-width="0.95"/>
  </g>
  <rect x="0.5" y="0.5" width="919" height="215" rx="10" fill="none" stroke="#FFFFFF" stroke-opacity="0.11" stroke-width="0.9"/>
</svg>'''


def build_readme(repos: list[dict[str, Any]]) -> str:
    tile_rows = []
    for i in range(0, len(repos), 2):
        pair = repos[i : i + 2]
        cells = [
            f'<a href="{r["url"]}"><img src="./assets/tiles/{r["name"]}.svg" alt="{esc(r["name"])}" width="49.2%" /></a>'
            for r in pair
        ]
        tile_rows.append(" ".join(cells))
    tiles_block = "\n\n".join(tile_rows)

    return f'''<div align="center">
  <img src="./assets/scene-01-hero.svg" alt="Zero Azimuth" width="100%" /><img src="./assets/scene-02-david.svg" alt="Zero Azimuth — David" width="100%" /><img src="./assets/scene-03-observer.svg" alt="An inquiring mind" width="100%" /><img src="./assets/scene-04-statement.svg" alt="Critically important statement" width="100%" /><img src="./assets/scene-05-quantum.svg" alt="What is Quantum, and how to Observe" width="100%" />
</div>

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
    parser = argparse.ArgumentParser()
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

    scenes = {
        "scene-01-hero.svg": build_hero_scene(seed),
        "scene-02-david.svg": build_text_scene("s2", seed, TEXT_DAVID),
        "scene-03-observer.svg": build_text_scene("s3", seed, TEXT_INQUIRING, with_observer=True),
        "scene-04-statement.svg": build_text_scene("s4", seed, TEXT_STATEMENT, elevated=True, bold_first_para=True),
        "scene-05-quantum.svg": build_text_scene("s5", seed, TEXT_QUANTUM, title="What is Quantum, and how to Observe:"),
    }

    for fname, content in scenes.items():
        if args.verify:
            ET.fromstring(content)
        (assets_dir / fname).write_text(content, encoding="utf-8")

    for idx, repo in enumerate(repos):
        tile_svg = build_repo_tile_svg(repo, idx, seed)
        if args.verify:
            ET.fromstring(tile_svg)
        (tiles_dir / f"{repo['name']}.svg").write_text(tile_svg, encoding="utf-8")

    (root / "README.md").write_text(build_readme(repos), encoding="utf-8")

    print(f"Generated 5 seamless volumetric SVG scenes + {len(repos)} etched black-glass tiles | seed={seed}")
    for fname in sorted(scenes):
        print(f"  - {fname}: {(assets_dir / fname).stat().st_size / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
