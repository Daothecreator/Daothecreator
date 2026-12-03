<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Zero Azimuth · Daothecreator</title>
<style>
  :root {
    --mx: 50vw;
    --my: 35vh;
    --void: #010203;
    --ink: #eef3f8;
    --ink-soft: #b8c4d2;
    --ink-muted: #7f8c9b;
    --ice: rgba(206, 232, 255, 0.85);
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    background: #000000;
    color: var(--ink);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
    font-size: 15.5px;
    line-height: 1.72;
    overflow-x: hidden;
    -webkit-font-smoothing: antialiased;
  }

  /* Volumetric Abyssal Physics Canvas (Behind Glass) */
  #void-canvas {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    z-index: 0;
    pointer-events: none;
  }

  /* Fibrous Melted-Polymer Black Smoke Overlay (Occasionally Encroaches Over Glass Edges) */
  #smoke-overlay {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    z-index: 20;
    pointer-events: none;
    mix-blend-mode: normal;
  }

  /* Architectural Glassmorphic Columns & Vertical Framing Guides */
  .arch-guides {
    position: fixed;
    inset: 0;
    max-width: 1120px;
    margin: 0 auto;
    pointer-events: none;
    z-index: 2;
    border-left: 1px solid rgba(255, 255, 255, 0.035);
    border-right: 1px solid rgba(255, 255, 255, 0.035);
  }

  main.stage {
    position: relative;
    z-index: 10;
    max-width: 1060px;
    margin: 0 auto;
    padding: 56px 24px 96px;
    display: flex;
    flex-direction: column;
    gap: 32px;
  }

  /* Black-Glass Architectural Pane with Real-Time First-Person Fresnel Edge Refraction */
  .glass-pane {
    position: relative;
    border-radius: 12px;
    background: linear-gradient(165deg, rgba(10, 13, 19, 0.64) 0%, rgba(3, 4, 7, 0.78) 60%, rgba(1, 2, 4, 0.86) 100%);
    backdrop-filter: blur(14px) saturate(110%);
    -webkit-backdrop-filter: blur(14px) saturate(110%);
    border: 1px solid rgba(255, 255, 255, 0.065);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.09),
      inset 0 -1px 0 rgba(255, 255, 255, 0.025),
      0 24px 60px rgba(0, 0, 0, 0.78);
    overflow: hidden;
    transition: border-color 0.25s ease, transform 0.25s ease;
  }

  /* Dynamic First-Person Light Specular Rim */
  .glass-pane::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    padding: 1px;
    background: radial-gradient(
      460px circle at var(--lx, 50%) var(--ly, 0%),
      rgba(255, 255, 255, 0.72),
      rgba(176, 214, 255, 0.26) 28%,
      rgba(255, 255, 255, 0.04) 58%,
      transparent 78%
    );
    -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;
    pointer-events: none;
  }

  /* Subtle Internal Surface Specular Sheen from Viewer Angle */
  .glass-pane::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    background: radial-gradient(
      520px circle at var(--lx, 50%) var(--ly, 0%),
      rgba(218, 236, 255, 0.055),
      transparent 55%
    );
    pointer-events: none;
  }

  .hero-pane {
    padding: 64px 44px;
    text-align: center;
  }
  .hero-title {
    margin: 0;
    font-size: clamp(28px, 4.4vw, 46px);
    font-weight: 300;
    letter-spacing: 0.36em;
    text-indent: 0.36em;
    color: #f5f9fd;
    text-shadow: 0 0 28px rgba(210, 232, 255, 0.14);
  }
  .hero-rule {
    width: 240px;
    height: 1px;
    margin: 24px auto;
    background: linear-gradient(90deg, transparent, rgba(220, 238, 255, 0.58), transparent);
  }
  .hero-role {
    margin: 0 auto;
    max-width: 780px;
    font-size: 16.5px;
    font-weight: 400;
    letter-spacing: 0.04em;
    color: var(--ink-soft);
  }

  .prose-pane {
    padding: 36px 42px;
  }
  .prose-pane p {
    margin: 0 0 18px 0;
    color: #d6dfe9;
    font-weight: 380;
  }
  .prose-pane p:last-child { margin-bottom: 0; }

  .statement-pane {
    padding: 36px 42px;
    background: linear-gradient(160deg, rgba(16, 20, 28, 0.78) 0%, rgba(4, 6, 10, 0.88) 100%);
    border-color: rgba(210, 232, 255, 0.16);
  }
  .statement-lead {
    font-size: 16px;
    font-weight: 500;
    letter-spacing: 0.015em;
    color: #f5f9fd;
    margin-bottom: 16px;
  }

  .quantum-title {
    margin: 0 0 20px 0;
    font-size: 19px;
    font-weight: 450;
    letter-spacing: 0.06em;
    color: #f3f7fc;
  }
  .observe-human {
    color: #ffffff;
    font-weight: 500;
    letter-spacing: 0.04em;
  }

  /* Black-Glass Repository Tiles Grid */
  .repo-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
  }
  @media (max-width: 780px) {
    .repo-grid { grid-template-columns: 1fr; }
    .hero-pane, .prose-pane, .statement-pane { padding: 28px 22px; }
  }

  a.repo-tile {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
    padding: 22px 24px;
    text-decoration: none;
    color: inherit;
    min-height: 122px;
  }
  a.repo-tile:hover {
    transform: translateY(-2px);
    border-color: rgba(220, 238, 255, 0.24);
  }
  .tile-content {
    flex: 1;
    min-width: 0;
    padding-right: 12px;
    border-right: 1px solid rgba(255, 255, 255, 0.06);
  }
  .tile-name {
    font-size: 15px;
    font-weight: 500;
    letter-spacing: 0.02em;
    color: #f2f6fb;
    margin-bottom: 8px;
    word-break: break-word;
  }
  .tile-desc {
    font-size: 13px;
    line-height: 1.5;
    color: var(--ink-muted);
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  /* Scratched / Etched Historical Alchemical Symbol on Black Glass */
  .tile-etch {
    flex: 0 0 72px;
    display: flex;
    align-items: center;
    justify-content: center;
    opacity: 0.88;
  }
  .tile-etch svg { overflow: visible; }
  .etch-groove {
    fill: none;
    stroke: #000000;
    stroke-width: 3.1;
    stroke-linecap: round;
    stroke-linejoin: round;
    transform: translate(1px, 1.2px);
    opacity: 0.9;
  }
  .etch-glint {
    fill: none;
    stroke: rgba(212, 232, 252, 0.56);
    stroke-width: 1.45;
    stroke-linecap: round;
    stroke-linejoin: round;
    transition: stroke 0.25s ease;
  }
  .etch-micro {
    fill: none;
    stroke: rgba(255, 255, 255, 0.62);
    stroke-width: 0.5;
    stroke-linecap: round;
    stroke-linejoin: round;
    transform: translate(-0.4px, -0.4px);
  }
  a.repo-tile:hover .etch-glint {
    stroke: rgba(242, 249, 255, 0.92);
  }

  .anchors {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px 22px;
    padding: 18px 24px;
    font-size: 13px;
    letter-spacing: 0.05em;
  }
  .anchors a {
    color: var(--ink-muted);
    text-decoration: none;
    transition: color 0.2s ease;
  }
  .anchors a:hover { color: #ffffff; }
</style>
</head>
<body>
  <canvas id="void-canvas"></canvas>
  <div class="arch-guides" aria-hidden="true"></div>

  <main class="stage">
    <section class="glass-pane hero-pane">
      <h1 class="hero-title">ZERO AZIMUTH</h1>
      <div class="hero-rule"></div>
      <p class="hero-role">Onto-architect &amp; First-Principles Systems executor, Quantum Observer, Human life effector, Vis executiva, Movens Facit.</p>
    </section>

    <section class="glass-pane prose-pane">
      <p>My name is David, and I am an independent professional. My scope of work and responsibilities are unlimited, as is my area of interest, as one of my primary goals is people, their rights, freedom, future, and quality of life. I am not an activist or a rights fighter. My position is based on strict fact verification, which is why I do not base conclusions on statistical data, as it is very unreliable. When working with data that often contains a significant percentage of uncertainty, accuracy in any calculations can be forgotten. Statistical data is undoubtedly important, but unfortunately, today they are used in all cases, which has created an incredible number of problems. When dealing with people in my work, 100% accuracy is required, because people are the cause, the main center from which everything begins. Therefore, I am aggressive (in the correct sense of the word) towards such phenomena as "human resources," which actually act in the opposite direction. But I can't say I have opponents, enemies, or anyone I would oppose, since, based on the accuracy of my calculations, there are only people in the world, and no one else who could take my opponent's position exists—aliens, reptilians, after all, are the only ones we're talking about. I don't tilt at windmills, so there's no point in fighting and defending human rights; there's every reason to put human rights and freedoms into action. Like absolutely any law, are mechanisms, and legality, justice, and satisfied will are the results these mechanisms produce.</p>
      <p>Zero Azimuth is my pseudonym, which I didn't choose. I have no explanation for how I came to use it, but I do have a clear understanding and meaning of this pseudonym as a life guide. I don't claim any rights to the pseudonym because, firstly, it generally applies to existing measurement systems, and secondly, absolutely anyone can accept this concept of a life guide, as I'll explain. Zero Azimuth translates as "True North." Its first use was widespread among sailors to measure the altitude of the North Star. The star's altitude determined latitude, and the star itself served as the physical embodiment of zero azimuth—the absolute north reference point from which all other directions were measured. Having lived with this pseudonym for a certain period of time, I came to appreciate its precise application: focusing on precision and true direction is precisely the same as the choice I made. So anyone can choose to move toward the right direction, and hopelessness simply doesn't exist, except perhaps the lack of will to make a choice.</p>
    </section>

    <section class="glass-pane prose-pane">
      <p>An inquiring mind, which in its essence is everything capable of observing and being observed, upon reaching ontological development, has a probability in which it can close itself off into self-observation, where, upon surpassing the completeness of its own observed state, it has the probability of creating a bifurcation point at which the process of self-observation becomes a point of oversaturation of the structure of selfhood through complication; meanwhile, development closed inward within its own structure no longer develops structurally and qualitatively, but instead oversaturates the point of observation, distorting its own structure and shifting the process into self-destruction, since by oversaturating the structure with semantics, an already full-fledged structure loses its properties, as a result of which it experiences a deficit of its own manifestation, mistakenly striving to compensate for its own erroneous self-sufficiency by parasitizing on the structural constituent of other forms of manifestation. In humans, this process is called egoism. From this it follows that the only true process is shifting the point of observation, upon reaching one's own completeness of understanding the structure, into outward observation—that is, co-participation with other forms observing and existing as observed. In this understanding, all control, possession, dominance, and superiority lose that erroneous understanding of these processes and are nothing other than a pronounced manifestation of a deficient mind with an oversaturated structure of semantic integrity—that is, these processes are not processes in their essence, but rather post-consequences representing a state of inferiority and parasitism, since oversaturating the structure of the integrity of self-observation leads to the degradation of meanings and the distortion of essence.</p>
    </section>

    <section class="glass-pane statement-pane">
      <p class="statement-lead">Critically important statement. I strongly advise treating all of my publications with equal weight to this statement:</p>
      <p>Every word, every code, and every repo and stated by me constitutes a serious act carrying intent and responsibility. Consequently, I want you to understand the following: full responsibility, in the form of awareness, is placed upon everyone who reads what I state. That is, by reading and comprehending what I say, you will be deemed informed; and just as I bear full responsibility for the veracity of what is stated, this includes the assignment of responsibility for awareness onto the reader.</p>
      <p>There is no need to be tense or perceive this as any form of discomfort; I present no threat and am not cornering you into a legal trap. I explain this responsibility of awareness solely in that the matters of which you become aware entail responsibility for the outcomes of inaction and disregard.</p>
      <p>In simple terms, whatever you choose to undertake or not undertake constitutes your conscious choice of the corresponding outcome.</p>
    </section>

    <section class="glass-pane prose-pane">
      <h2 class="quantum-title">What is Quantum, and how to Observe:</h2>
      <p>How did the idea emerge that consciousness enters any alternative realities, if there is still no clear understanding of what consciousness is? Here is this understanding:</p>
      <p>In the infinite field of all possible probabilities, everything is in a state of chaos; however, as far as we know, even chaos in its structure possesses order. This is perfectly described by the Sierpinski fractal.</p>
      <p>In the chaotic field of probabilities, a beginning appears. Probabilities begin to self-organize into order, which subsequently begins to observe itself. Thus consciousness appears, thus the observer appears.</p>
      <p>An interest in self-knowledge is born. It has only just appeared and strives to study itself. While observing itself, this observer continues to see the infinite field of all possible probabilities. Having studied itself, a striving for development arises within it. Here consciousness sees the prospect of choosing a probability and projecting it onto itself.</p>
      <p>Given that observation during the study of itself has transitioned into the choice of probabilities for development, it has realized that besides itself there exists the choice of all that is possible. By choosing qualitative probabilities, the conscious observer collapses them by means of the wave function into reality — that which is so loved to be called illusion and projection.</p>
      <p>In essence, that is exactly how it is. Allowing or not allowing probabilities before making a choice, the observer first projects them in his consciousness. But there is an important point: responsibility appears here, where the conscious observer manifests responsibility by allowing or not allowing that which he collapses into the reality he had previously projected, while understanding the consequences.</p>
      <p>He is the first cause, choice, responsibility, and the one who decides to what extent his consequences will be of high quality. I think the essence is already clear, and it is visible how this observer has now completely rejected or forgotten about responsibility, especially forgetting that what he now sees is the result of the self he has forgotten himself to be.</p>
      <p>Here also appears the important role of faith, as nothing other than the instrument of the creator which allows choosing what will be next. If one looks around, one can logically arrive at the understanding that everything occurring is forgotten responsibility for the future. All around there is only the observer who has begun simply to look, and this is a huge difference between processes in comparison with observation.</p>
      <p>The origin of the word proceeds from “to uphold/keep watch over,” as with the guardians of the law or the observance of agreements. This critically differs from simply looking. The word means an act, an action. In order to uphold something, an action is required that will leave the fact of correspondence to this reality. <span class="observe-human">Observe Human.</span></p>
    </section>

    <section class="repo-grid" aria-label="Repositories">
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/VAKNAINSTARVERTHALOK" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">VAKNAINSTARVERTHALOK</div>
          <div class="tile-desc">An idea reaches its maximum realized scale and quality only when its creator doesn&#x27;t become a huckster, and their idea doesn&#x27;t become a commodity for sale.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,12 A38,38 0 1,0 50,88 A38,38 0 1,0 50,12 M50,14 L82,69 L18,69 Z M34,39 L66,39 L66,69 L34,69 Z M50,45 A9,9 0 1,0 50,63 A9,9 0 1,0 50,45"/>
            <path class="etch-glint" d="M50,12 A38,38 0 1,0 50,88 A38,38 0 1,0 50,12 M50,14 L82,69 L18,69 Z M34,39 L66,39 L66,69 L34,69 Z M50,45 A9,9 0 1,0 50,63 A9,9 0 1,0 50,45"/>
            <path class="etch-micro" d="M50,12 A38,38 0 1,0 50,88 A38,38 0 1,0 50,12 M50,14 L82,69 L18,69 Z M34,39 L66,39 L66,69 L34,69 Z M50,45 A9,9 0 1,0 50,63 A9,9 0 1,0 50,45"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Deep-Black" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Deep-Black</div>
          <div class="tile-desc">Highly accurate information about the main causes of the current state of the real world.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M24,24 L76,24 L50,62 Z M50,62 L50,88 M36,72 L64,72 M39,81 L61,81"/>
            <path class="etch-glint" d="M24,24 L76,24 L50,62 Z M50,62 L50,88 M36,72 L64,72 M39,81 L61,81"/>
            <path class="etch-micro" d="M24,24 L76,24 L50,62 Z M50,62 L50,88 M36,72 L64,72 M39,81 L61,81"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/17" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">17</div>
          <div class="tile-desc">A precise, self-expanding, mathematically precise, causal data array that observes, records, and suppresses destructive activity.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M18,50 L82,50"/>
            <path class="etch-glint" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M18,50 L82,50"/>
            <path class="etch-micro" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M18,50 L82,50"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/13.10.1307" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">13.10.1307</div>
          <div class="tile-desc">MENE, MENE, TEKEL, UPHARSIN</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,14 L76,56 L24,56 Z M50,56 L50,88 M35,72 L65,72"/>
            <path class="etch-glint" d="M50,14 L76,56 L24,56 Z M50,56 L50,88 M35,72 L65,72"/>
            <path class="etch-micro" d="M50,14 L76,56 L24,56 Z M50,56 L50,88 M35,72 L65,72"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/An-instrument-of-unfailing-precision" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">An-instrument-of-unfailing-precision</div>
          <div class="tile-desc">The Laplace demon principle in action, through the causality equation and chronological compilation of data from immutable archives and registries.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M34,82 L34,54 C34,36 42,26 50,26 C58,26 66,36 66,54 L66,82 Z M44,27 C52,18 68,20 82,42 M30,82 L70,82"/>
            <path class="etch-glint" d="M34,82 L34,54 C34,36 42,26 50,26 C58,26 66,36 66,54 L66,82 Z M44,27 C52,18 68,20 82,42 M30,82 L70,82"/>
            <path class="etch-micro" d="M34,82 L34,54 C34,36 42,26 50,26 C58,26 66,36 66,54 L66,82 Z M44,27 C52,18 68,20 82,42 M30,82 L70,82"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/ABSOLUTE" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">ABSOLUTE</div>
          <div class="tile-desc">A next-generation imperative platform for everyone, with zero data collection, completely free, and user-controlled on any local device, running on any OS.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,16 A34,34 0 1,0 50,84 A34,34 0 1,0 50,16 M50,46 A4,4 0 1,0 50,54 A4,4 0 1,0 50,46"/>
            <path class="etch-glint" d="M50,16 A34,34 0 1,0 50,84 A34,34 0 1,0 50,16 M50,46 A4,4 0 1,0 50,54 A4,4 0 1,0 50,46"/>
            <path class="etch-micro" d="M50,16 A34,34 0 1,0 50,84 A34,34 0 1,0 50,16 M50,46 A4,4 0 1,0 50,54 A4,4 0 1,0 50,46"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/zafla-sip-v4" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">zafla-sip-v4</div>
          <div class="tile-desc">ZAFLA Sovereign Intelligence Platform v4 — Unified legal intelligence, BiCA attestation, and ZAFLA legal act generation system.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,42 A22,22 0 1,0 50,86 A22,22 0 1,0 50,42 M50,14 L50,42 M36,26 L64,26"/>
            <path class="etch-glint" d="M50,42 A22,22 0 1,0 50,86 A22,22 0 1,0 50,42 M50,14 L50,42 M36,26 L64,26"/>
            <path class="etch-micro" d="M50,42 A22,22 0 1,0 50,86 A22,22 0 1,0 50,42 M50,14 L50,42 M36,26 L64,26"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/CASL-Semantic" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">CASL-Semantic</div>
          <div class="tile-desc">Highest informational, logic and action order.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,16 L82,78 L18,78 Z M26,44 L74,44"/>
            <path class="etch-glint" d="M50,16 L82,78 L18,78 Z M26,44 L74,44"/>
            <path class="etch-micro" d="M50,16 L82,78 L18,78 Z M26,44 L74,44"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Alphabet-Control-Manifold-Formal-Verification-Suite" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Alphabet-Control-Manifold-Formal-Verification-Suite</div>
          <div class="tile-desc">Alphabet Inc. Core Infrastructure: Formal Verification, Physical Architecture Reality, and Causal Vulnerability Chains.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M42,38 A22,22 0 1,0 42,82 A22,22 0 1,0 42,38 M57,44 L80,21 M62,21 L80,21 L80,39"/>
            <path class="etch-glint" d="M42,38 A22,22 0 1,0 42,82 A22,22 0 1,0 42,38 M57,44 L80,21 M62,21 L80,21 L80,39"/>
            <path class="etch-micro" d="M42,38 A22,22 0 1,0 42,82 A22,22 0 1,0 42,38 M57,44 L80,21 M62,21 L80,21 L80,39"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/eBPF-Settlment" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">eBPF-Settlment</div>
          <div class="tile-desc">Tool of transparency.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M35,16 C35,28 65,28 65,16 M50,30 A17,17 0 1,0 50,64 A17,17 0 1,0 50,30 M50,64 L50,88 M37,76 L63,76"/>
            <path class="etch-glint" d="M35,16 C35,28 65,28 65,16 M50,30 A17,17 0 1,0 50,64 A17,17 0 1,0 50,30 M50,64 L50,88 M37,76 L63,76"/>
            <path class="etch-micro" d="M35,16 C35,28 65,28 65,16 M50,30 A17,17 0 1,0 50,64 A17,17 0 1,0 50,30 M50,64 L50,88 M37,76 L63,76"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/epstein-network-2026" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">epstein-network-2026</div>
          <div class="tile-desc">An interdepartmental evidence registry and a package of ready-made procedural acts stitching together 195 persons and 58 structures.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M18,74 L82,74 M18,58 L36,58 A14,14 0 0,1 64,58 L82,58 M50,24 L50,44 M42,32 L50,24 L58,32"/>
            <path class="etch-glint" d="M18,74 L82,74 M18,58 L36,58 A14,14 0 0,1 64,58 L82,58 M50,24 L50,44 M42,32 L50,24 L58,32"/>
            <path class="etch-micro" d="M18,74 L82,74 M18,58 L36,58 A14,14 0 0,1 64,58 L82,58 M50,24 L50,44 M42,32 L50,24 L58,32"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/GLOBAL-REPROGENETICS-EUGENICS-POPULATION-CONTROL-COMPENDIUM-NOVEMBER-2026-" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">GLOBAL-REPROGENETICS-EUGENICS-POPULATION-CONTROL-COMPENDIUM-NOVEMBER-2026-</div>
          <div class="tile-desc">Biological threats of mass destruction.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M18,62 L40,26 L62,62 Z M38,62 L60,26 L82,62 Z M14,62 L86,62"/>
            <path class="etch-glint" d="M18,62 L40,26 L62,62 Z M38,62 L60,26 L82,62 Z M14,62 L86,62"/>
            <path class="etch-micro" d="M18,62 L40,26 L62,62 Z M38,62 L60,26 L82,62 Z M14,62 L86,62"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Facts-more-accurate-than-cesium-133-isotope" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Facts-more-accurate-than-cesium-133-isotope</div>
          <div class="tile-desc">Real-world facts more precise than the oscillation frequency of the cesium-133 isotope. Data for changing the world for the better.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,16 L83,78 L17,78 Z"/>
            <path class="etch-glint" d="M50,16 L83,78 L17,78 Z"/>
            <path class="etch-micro" d="M50,16 L83,78 L17,78 Z"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Zero-Sound-Box" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Zero-Sound-Box</div>
          <div class="tile-desc">An app for a new experience of audio listening that lets you feel it, hear it, observe, heal and discover your essence.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M17,22 L83,22 L50,84 Z"/>
            <path class="etch-glint" d="M17,22 L83,22 L50,84 Z"/>
            <path class="etch-micro" d="M17,22 L83,22 L50,84 Z"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/resonance-app" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">resonance-app</div>
          <div class="tile-desc">Resonance — free therapeutic frequency PWA. No registration, no data collection, pure frequencies for wellbeing.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M62,18 A32,32 0 1,0 62,82 A24,28 0 1,1 62,18 Z"/>
            <path class="etch-glint" d="M62,18 A32,32 0 1,0 62,82 A24,28 0 1,1 62,18 Z"/>
            <path class="etch-micro" d="M62,18 A32,32 0 1,0 62,82 A24,28 0 1,1 62,18 Z"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Frequency-resonance" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Frequency-resonance</div>
          <div class="tile-desc">App to heal body and nervous system.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M28,24 L50,76 L72,24 M26,48 L74,48 M50,16 L50,86"/>
            <path class="etch-glint" d="M28,24 L50,76 L72,24 M26,48 L74,48 M50,16 L50,86"/>
            <path class="etch-micro" d="M28,24 L50,76 L72,24 M26,48 L74,48 M50,16 L50,86"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Ontogenesys-omega" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Ontogenesys-omega</div>
          <div class="tile-desc">Quantum audio resonator.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M36,24 A24,24 0 1,0 36,76 A17,21 0 1,1 36,24 M64,28 A22,22 0 1,0 64,72 A22,22 0 1,0 64,28 M64,47 A3,3 0 1,0 64,53 A3,3 0 1,0 64,47"/>
            <path class="etch-glint" d="M36,24 A24,24 0 1,0 36,76 A17,21 0 1,1 36,24 M64,28 A22,22 0 1,0 64,72 A22,22 0 1,0 64,28 M64,47 A3,3 0 1,0 64,53 A3,3 0 1,0 64,47"/>
            <path class="etch-micro" d="M36,24 A24,24 0 1,0 36,76 A17,21 0 1,1 36,24 M64,28 A22,22 0 1,0 64,72 A22,22 0 1,0 64,28 M64,47 A3,3 0 1,0 64,53 A3,3 0 1,0 64,47"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/AcousticForge" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">AcousticForge</div>
          <div class="tile-desc">Acoustic synthesis and sound architecture.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,16 A22,22 0 1,0 50,60 A22,22 0 1,0 50,16 M50,60 L50,88 M36,74 L64,74"/>
            <path class="etch-glint" d="M50,16 A22,22 0 1,0 50,60 A22,22 0 1,0 50,16 M50,60 L50,88 M36,74 L64,74"/>
            <path class="etch-micro" d="M50,16 A22,22 0 1,0 50,60 A22,22 0 1,0 50,16 M50,60 L50,88 M36,74 L64,74"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Aether" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Aether</div>
          <div class="tile-desc">Net frequency signal.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,14 L61,82 L20,38 L80,38 L39,82 Z"/>
            <path class="etch-glint" d="M50,14 L61,82 L20,38 L80,38 L39,82 Z"/>
            <path class="etch-micro" d="M50,14 L61,82 L20,38 L80,38 L39,82 Z"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/KU-SIM" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">KU-SIM</div>
          <div class="tile-desc">Artificial Intellectual Entity.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M50,18 L50,82"/>
            <path class="etch-glint" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M50,18 L50,82"/>
            <path class="etch-micro" d="M50,18 A32,32 0 1,0 50,82 A32,32 0 1,0 50,18 M50,18 L50,82"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/DA-AT" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">DA-AT</div>
          <div class="tile-desc">Auto-Entity source repository.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M34,20 C34,36 66,36 66,20 M50,36 A20,20 0 1,0 50,76 A20,20 0 1,0 50,36 M32,84 L68,84"/>
            <path class="etch-glint" d="M34,20 C34,36 66,36 66,20 M50,36 A20,20 0 1,0 50,76 A20,20 0 1,0 50,36 M32,84 L68,84"/>
            <path class="etch-micro" d="M34,20 C34,36 66,36 66,20 M50,36 A20,20 0 1,0 50,76 A20,20 0 1,0 50,36 M32,84 L68,84"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/zafla-full" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">zafla-full</div>
          <div class="tile-desc">Full-stack TypeScript modules.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M26,34 C26,18 48,18 48,34 C48,48 34,56 26,64 L76,64 M62,24 L62,86"/>
            <path class="etch-glint" d="M26,34 C26,18 48,18 48,34 C48,48 34,56 26,64 L76,64 M62,24 L62,86"/>
            <path class="etch-micro" d="M26,34 C26,18 48,18 48,34 C48,48 34,56 26,64 L76,64 M62,24 L62,86"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Zero-Azimuth" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Zero-Azimuth</div>
          <div class="tile-desc">Core Python workspace.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M28,78 L28,42 A22,22 0 0,1 72,42 L72,78 M20,78 L36,78 M64,78 L80,78 M50,32 L50,66"/>
            <path class="etch-glint" d="M28,78 L28,42 A22,22 0 0,1 72,42 L72,78 M20,78 L36,78 M64,78 L80,78 M50,32 L50,66"/>
            <path class="etch-micro" d="M28,78 L28,42 A22,22 0 0,1 72,42 L72,78 M20,78 L36,78 M64,78 L80,78 M50,32 L50,66"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Google-LLC-Alphabet-inc-infrastructure" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Google-LLC-Alphabet-inc-infrastructure</div>
          <div class="tile-desc">Sovereignty &amp; TEE, Zero-Trust Access, ALTS, EKM, OHTTP, Edge OS &amp; Sensors.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M34,16 L34,74 M22,28 L46,28 M34,46 C48,34 68,40 66,58 C64,70 54,78 68,84"/>
            <path class="etch-glint" d="M34,16 L34,74 M22,28 L46,28 M34,46 C48,34 68,40 66,58 C64,70 54,78 68,84"/>
            <path class="etch-micro" d="M34,16 L34,74 M22,28 L46,28 M34,46 C48,34 68,40 66,58 C64,70 54,78 68,84"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Zero-Azimuth-wintershield-fbi" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Zero-Azimuth-wintershield-fbi</div>
          <div class="tile-desc">Operation Winter SHIELD — post-quantum capable, hardware-rooted cyber defense platform.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,20 A30,30 0 1,0 50,80 A30,30 0 1,0 50,20 M50,20 L50,80 M20,50 L80,50 M20,20 L20,80 M80,20 L80,80"/>
            <path class="etch-glint" d="M50,20 A30,30 0 1,0 50,80 A30,30 0 1,0 50,20 M50,20 L50,80 M20,50 L80,50 M20,20 L20,80 M80,20 L80,80"/>
            <path class="etch-micro" d="M50,20 A30,30 0 1,0 50,80 A30,30 0 1,0 50,20 M50,20 L50,80 M20,50 L80,50 M20,20 L20,80 M80,20 L80,80"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Awesome---transnational-criminal-audits-by-Zero-Azimuth-" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Awesome---transnational-criminal-audits-by-Zero-Azimuth-</div>
          <div class="tile-desc">Forensic documentation of transnational criminal infrastructure. Real beneficiaries, actual account holders, verified connections.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,18 A30,30 0 1,0 50,78 A30,30 0 1,0 50,18 M38,42 A4,4 0 1,0 38,50 A4,4 0 1,0 38,42 M62,42 A4,4 0 1,0 62,50 A4,4 0 1,0 62,42 M50,58 A4,4 0 1,0 50,66 A4,4 0 1,0 50,58"/>
            <path class="etch-glint" d="M50,18 A30,30 0 1,0 50,78 A30,30 0 1,0 50,18 M38,42 A4,4 0 1,0 38,50 A4,4 0 1,0 38,42 M62,42 A4,4 0 1,0 62,50 A4,4 0 1,0 62,42 M50,58 A4,4 0 1,0 50,66 A4,4 0 1,0 50,58"/>
            <path class="etch-micro" d="M50,18 A30,30 0 1,0 50,78 A30,30 0 1,0 50,18 M38,42 A4,4 0 1,0 38,50 A4,4 0 1,0 38,42 M62,42 A4,4 0 1,0 62,50 A4,4 0 1,0 62,42 M50,58 A4,4 0 1,0 50,66 A4,4 0 1,0 50,58"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/ego-development-group" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">ego-development-group</div>
          <div class="tile-desc">Here is the reason why the world is in this condition we live in.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M18,22 L82,22 L50,84 Z M26,56 L74,56"/>
            <path class="etch-glint" d="M18,22 L82,22 L50,84 Z M26,56 L74,56"/>
            <path class="etch-micro" d="M18,22 L82,22 L50,84 Z M26,56 L74,56"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Database" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Database</div>
          <div class="tile-desc">Files produced over 5 months.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,14 L50,86 M14,50 L86,50 M24,24 L76,76 M76,24 L24,76"/>
            <path class="etch-glint" d="M50,14 L50,86 M14,50 L86,50 M24,24 L76,76 M76,24 L24,76"/>
            <path class="etch-micro" d="M50,14 L50,86 M14,50 L86,50 M24,24 L76,76 M76,24 L24,76"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/ObtainX" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">ObtainX</div>
          <div class="tile-desc">Get Android app updates straight from the source. Install them any way you want.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,16 L50,84 M28,32 C28,20 72,20 72,32 C72,44 28,44 28,56 C28,68 72,68 72,56 M34,74 L66,74"/>
            <path class="etch-glint" d="M50,16 L50,84 M28,32 C28,20 72,20 72,32 C72,44 28,44 28,56 C28,68 72,68 72,56 M34,74 L66,74"/>
            <path class="etch-micro" d="M50,16 L50,84 M28,32 C28,20 72,20 72,32 C72,44 28,44 28,56 C28,68 72,68 72,56 M34,74 L66,74"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/azimuth-ai-assistant" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">azimuth-ai-assistant</div>
          <div class="tile-desc">Local Kotlin assistant client.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,14 L76,52 L24,52 Z M50,52 L50,86 M34,64 L66,64 M34,76 L66,76"/>
            <path class="etch-glint" d="M50,14 L76,52 L24,52 Z M50,52 L50,86 M34,64 L66,64 M34,76 L66,76"/>
            <path class="etch-micro" d="M50,14 L76,52 L24,52 Z M50,52 L50,86 M34,64 L66,64 M34,76 L66,76"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/zero-azimuth-logo" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">zero-azimuth-logo</div>
          <div class="tile-desc">Onto-architect &amp; First-Principles Systems executor, Quantum Observer, Human life effector, Vis executiva, Movens Facit.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M22,68 C22,42 38,24 50,24 C62,24 78,42 78,68 M34,68 C34,50 42,38 50,38 C58,38 66,50 66,68 M22,76 L78,76"/>
            <path class="etch-glint" d="M22,68 C22,42 38,24 50,24 C62,24 78,42 78,68 M34,68 C34,50 42,38 50,38 C58,38 66,50 66,68 M22,76 L78,76"/>
            <path class="etch-micro" d="M22,68 C22,42 38,24 50,24 C62,24 78,42 78,68 M34,68 C34,50 42,38 50,38 C58,38 66,50 66,68 M22,76 L78,76"/>
          </svg>
        </div>
      </a>
      <a class="repo-tile glass-pane" href="https://github.com/Daothecreator/Daothecreator" target="_blank" rel="noopener noreferrer">
        <div class="tile-content">
          <div class="tile-name">Daothecreator</div>
          <div class="tile-desc">Profile architecture.</div>
        </div>
        <div class="tile-etch" aria-hidden="true">
          <svg viewBox="0 0 100 100" width="68" height="68">
            <path class="etch-groove" d="M50,22 A26,26 0 1,0 50,74 A26,26 0 1,0 50,22 M50,12 L50,86 M22,48 L12,48 M78,48 L88,48"/>
            <path class="etch-glint" d="M50,22 A26,26 0 1,0 50,74 A26,26 0 1,0 50,22 M50,12 L50,86 M22,48 L12,48 M78,48 L88,48"/>
            <path class="etch-micro" d="M50,22 A26,26 0 1,0 50,74 A26,26 0 1,0 50,22 M50,12 L50,86 M22,48 L12,48 M78,48 L88,48"/>
          </svg>
        </div>
      </a>
    </section>

    <footer class="glass-pane anchors">
      <a href="https://orcid.org/0009-0001-2102-3821" target="_blank" rel="noopener">ORCID 0009-0001-2102-3821</a>
      <a href="https://doi.org/10.5281/zenodo.22057113" target="_blank" rel="noopener">DOI 10.5281/zenodo.22057113</a>
      <a href="https://zeroisthe.one" target="_blank" rel="noopener">zeroisthe.one</a>
      <a href="https://www.youtube.com/@ZeroAzimuthVivifactor" target="_blank" rel="noopener">YouTube</a>
      <a href="https://www.linkedin.com/in/zeroazimuthvivifactor" target="_blank" rel="noopener">LinkedIn</a>
    </footer>
  </main>

  <canvas id="smoke-overlay"></canvas>

  <script>
  (() => {
    const voidCanvas = document.getElementById('void-canvas');
    const vctx = voidCanvas.getContext('2d');
    const smokeCanvas = document.getElementById('smoke-overlay');
    const sctx = smokeCanvas.getContext('2d');

    let W = window.innerWidth, H = window.innerHeight, DPR = Math.min(window.devicePixelRatio || 1, 2);
    const light = { x: W * 0.5, y: H * 0.35, tx: W * 0.5, ty: H * 0.35, moved: false };

    function resize() {
      W = window.innerWidth; H = window.innerHeight;
      DPR = Math.min(window.devicePixelRatio || 1, 2);
      for (const c of [voidCanvas, smokeCanvas]) {
        c.width = Math.floor(W * DPR);
        c.height = Math.floor(H * DPR);
        c.style.width = W + 'px';
        c.style.height = H + 'px';
      }
      vctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      sctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    }
    window.addEventListener('resize', resize);
    resize();

    // First-person viewer light tracking across every black-glass pane & etched tile
    const panes = Array.from(document.querySelectorAll('.glass-pane'));
    function updateGlassLight(cx, cy) {
      for (const el of panes) {
        const r = el.getBoundingClientRect();
        if (r.bottom < -300 || r.top > H + 300) continue;
        el.style.setProperty('--lx', (cx - r.left) + 'px');
        el.style.setProperty('--ly', (cy - r.top) + 'px');
      }
    }

    window.addEventListener('pointermove', (e) => {
      light.tx = e.clientX;
      light.ty = e.clientY;
      light.moved = true;
    }, { passive: true });

    // 1. Chaotic Liquid Mercury Spheres -> Implosion -> Flash -> Kinetic Ripple Waves
    const mercuries = [];
    const ripples = [];
    function spawnMercury() {
      // Prefer peripheral dark space or deep behind edges
      const side = Math.random();
      const x = side < 0.4 ? Math.random() * W * 0.24 : (side < 0.8 ? W * (0.76 + Math.random() * 0.24) : W * (0.2 + Math.random() * 0.6));
      const y = Math.random() * H;
      mercuries.push({
        x, y,
        maxR: 18 + Math.random() * 34,
        age: 0,
        growDur: 3.4 + Math.random() * 4.2,
        implodeDur: 0.28 + Math.random() * 0.14,
        flashed: false,
        flashAlpha: 0,
        wobblePhase: Math.random() * Math.PI * 2,
      });
    }
    spawnMercury();

    // 2. Photorealistic Falling White / Sky-Blue Sparks leaving ~1s luminous scratch
    const sparks = [];
    function spawnSpark() {
      const x = Math.random() * W;
      const y = Math.random() * H * 0.65;
      const angle = (Math.random() < 0.5 ? 0.42 : Math.PI - 0.42) + (Math.random() - 0.5) * 0.45;
      const len = 140 + Math.random() * 240;
      const isSky = Math.random() > 0.42;
      sparks.push({
        x1: x, y1: y,
        x2: x + Math.cos(angle) * len,
        y2: y + Math.sin(angle) * len,
        age: 0,
        streakDur: 0.22 + Math.random() * 0.14,
        fadeDur: 0.95 + Math.random() * 0.45,
        color: isSky ? '154, 214, 255' : '242, 248, 255',
      });
    }

    // 3. Fleeting Observer Presence in Deep Black Fog (brief <0.9s glimpse)
    let observer = null;
    let nextObserverAt = 5 + Math.random() * 8;
    function spawnObserver() {
      const leftSide = Math.random() < 0.5;
      observer = {
        x: leftSide ? W * (0.08 + Math.random() * 0.14) : W * (0.78 + Math.random() * 0.14),
        y: H * (0.28 + Math.random() * 0.44),
        scale: 0.78 + Math.random() * 0.42,
        age: 0,
        dur: 0.95 + Math.random() * 0.35,
      };
    }

    // 4. Fibrous Melted-Polymer Black Smoke Filaments (stretched ribbons encroaching over edges)
    const filaments = Array.from({ length: 7 }, (_, i) => ({
      baseY: H * (0.12 + i * 0.14),
      amp: 26 + Math.random() * 44,
      speed: 0.08 + Math.random() * 0.11,
      phase: Math.random() * Math.PI * 2,
      width: 14 + Math.random() * 28,
      dir: i % 2 === 0 ? 1 : -1,
    }));

    let lastT = performance.now();
    let elapsed = 0;
    let nextMercuryAt = 2.2;
    let nextSparkAt = 3.5;

    function render(now) {
      const dt = Math.min((now - lastT) / 1000, 0.05);
      lastT = now;
      elapsed += dt;

      if (!light.moved) {
        light.tx = W * (0.5 + 0.18 * Math.sin(elapsed * 0.23));
        light.ty = H * (0.38 + 0.14 * Math.cos(elapsed * 0.17));
      }
      light.x += (light.tx - light.x) * 0.08;
      light.y += (light.ty - light.y) * 0.08;
      updateGlassLight(light.x, light.y);

      // --- Clear & Render Volumetric Darkness ---
      vctx.fillStyle = '#010203';
      vctx.fillRect(0, 0, W, H);

      // Subtle volumetric first-person light falloff in deep space
      const amb = vctx.createRadialGradient(light.x, light.y, 0, light.x, light.y, Math.max(W, H) * 0.62);
      amb.addColorStop(0, 'rgba(24, 34, 48, 0.22)');
      amb.addColorStop(0.45, 'rgba(6, 9, 14, 0.10)');
      amb.addColorStop(1, 'rgba(0, 0, 0, 0)');
      vctx.fillStyle = amb;
      vctx.fillRect(0, 0, W, H);

      // Spawn schedules
      if (elapsed >= nextMercuryAt) {
        if (mercuries.length < 4) spawnMercury();
        nextMercuryAt = elapsed + 2.6 + Math.random() * 4.4;
      }
      if (elapsed >= nextSparkAt) {
        spawnSpark();
        nextSparkAt = elapsed + 3.2 + Math.random() * 6.8;
      }
      if (!observer && elapsed >= nextObserverAt) {
        spawnObserver();
        nextObserverAt = elapsed + 16 + Math.random() * 18;
      }

      // --- Render Fleeting Observer in Deep Black Mist ---
      if (observer) {
        observer.age += dt;
        const p = observer.age / observer.dur;
        if (p >= 1) {
          observer = null;
        } else {
          const a = Math.sin(p * Math.PI) * 0.34;
          vctx.save();
          vctx.translate(observer.x, observer.y);
          vctx.scale(observer.scale, observer.scale);
          vctx.filter = 'blur(9px)';
          // Dark mist shoulders
          vctx.fillStyle = `rgba(14, 19, 28, ${a * 1.4})`;
          vctx.beginPath();
          vctx.moveTo(-72, 130);
          vctx.bezierCurveTo(-64, 58, -32, 36, 0, 36);
          vctx.bezierCurveTo(32, 36, 64, 58, 72, 130);
          vctx.closePath();
          vctx.fill();
          // Diffused veil of light instead of a face
          const fg = vctx.createRadialGradient(0, -8, 2, 0, -8, 34);
          fg.addColorStop(0, `rgba(235, 245, 255, ${a * 1.35})`);
          fg.addColorStop(0.45, `rgba(170, 206, 242, ${a * 0.55})`);
          fg.addColorStop(1, 'rgba(0, 0, 0, 0)');
          vctx.fillStyle = fg;
          vctx.beginPath();
          vctx.ellipse(0, -8, 26, 34, 0, 0, Math.PI * 2);
          vctx.fill();
          vctx.restore();
        }
      }

      // --- Render Kinetic Water-Like Ripples Illuminated Only by First-Person Light ---
      for (let i = ripples.length - 1; i >= 0; i--) {
        const rp = ripples[i];
        rp.age += dt;
        const t = rp.age / rp.dur;
        if (t >= 1) { ripples.splice(i, 1); continue; }
        const rx = rp.maxR * (1 - Math.pow(1 - t, 2.2));
        const ry = rx * 0.52;
        const alpha = (1 - t) * (1 - t) * rp.peakAlpha;
        // Angle toward first-person light source determines where the specular crest shines
        const ang = Math.atan2(light.y - rp.y, light.x - rp.x);
        const gx1 = rp.x + Math.cos(ang) * rx;
        const gy1 = rp.y + Math.sin(ang) * ry;
        const gx2 = rp.x - Math.cos(ang) * rx;
        const gy2 = rp.y - Math.sin(ang) * ry;
        const rg = vctx.createLinearGradient(gx1, gy1, gx2, gy2);
        rg.addColorStop(0, `rgba(245, 250, 255, ${alpha})`);
        rg.addColorStop(0.28, `rgba(148, 194, 236, ${alpha * 0.35})`);
        rg.addColorStop(0.62, 'rgba(4, 6, 10, 0)');
        rg.addColorStop(1, `rgba(204, 228, 252, ${alpha * 0.55})`);
        vctx.strokeStyle = rg;
        vctx.lineWidth = 1.25 * (1 - t * 0.45);
        vctx.beginPath();
        vctx.ellipse(rp.x, rp.y, Math.max(1, rx), Math.max(1, ry), 0, 0, Math.PI * 2);
        vctx.stroke();
      }

      // --- Render Liquid Mercury Spheres & Implosions ---
      for (let i = mercuries.length - 1; i >= 0; i--) {
        const m = mercuries[i];
        m.age += dt;
        let r = 0;
        if (m.age < m.growDur) {
          const p = m.age / m.growDur;
          r = m.maxR * Math.sin(p * Math.PI * 0.5);
        } else if (m.age < m.growDur + m.implodeDur) {
          const p = (m.age - m.growDur) / m.implodeDur;
          r = m.maxR * Math.pow(1 - p, 2.8);
        } else if (!m.flashed) {
          m.flashed = true;
          m.flashAlpha = 1.0;
          // Emit 3 staggered kinetic ripple rings
          for (let k = 0; k < 3; k++) {
            ripples.push({
              x: m.x, y: m.y,
              maxR: 150 + k * 65 + Math.random() * 50,
              age: -k * 0.22,
              dur: 4.2 + k * 0.85,
              peakAlpha: 0.62 - k * 0.14,
            });
          }
        }

        if (r > 0.6) {
          // Vector toward first-person light for photorealistic mercury specular reflection
          const dx = light.x - m.x, dy = light.y - m.y;
          const dist = Math.hypot(dx, dy) || 1;
          const hx = m.x + (dx / dist) * r * 0.36;
          const hy = m.y + (dy / dist) * r * 0.36;
          const mg = vctx.createRadialGradient(hx, hy, r * 0.04, m.x, m.y, r);
          mg.addColorStop(0, '#ffffff');
          mg.addColorStop(0.16, '#d6e2ef');
          mg.addColorStop(0.42, '#536070');
          mg.addColorStop(0.76, '#10141c');
          mg.addColorStop(1, '#010204');
          vctx.fillStyle = mg;
          vctx.beginPath();
          // Subtle isomorphic liquid wobble
          const wob = 1 + 0.04 * Math.sin(m.age * 2.4 + m.wobblePhase);
          vctx.ellipse(m.x, m.y, r * wob, r / wob, m.age * 0.2, 0, Math.PI * 2);
          vctx.fill();
        }

        if (m.flashed) {
          m.flashAlpha -= dt * 3.1;
          if (m.flashAlpha > 0) {
            const fr = 48 * (1.2 - m.flashAlpha * 0.6);
            const fl = vctx.createRadialGradient(m.x, m.y, 0, m.x, m.y, fr);
            fl.addColorStop(0, `rgba(255, 255, 255, ${m.flashAlpha})`);
            fl.addColorStop(0.25, `rgba(196, 232, 255, ${m.flashAlpha * 0.72})`);
            fl.addColorStop(1, 'rgba(0, 0, 0, 0)');
            vctx.fillStyle = fl;
            vctx.beginPath();
            vctx.arc(m.x, m.y, fr, 0, Math.PI * 2);
            vctx.fill();
          } else {
            mercuries.splice(i, 1);
          }
        }
      }

      // --- Render Falling White / Sky-Blue Sparks & 1s Luminous Scratches ---
      for (let i = sparks.length - 1; i >= 0; i--) {
        const sp = sparks[i];
        sp.age += dt;
        if (sp.age > sp.streakDur + sp.fadeDur) { sparks.splice(i, 1); continue; }
        const headT = Math.min(1, sp.age / sp.streakDur);
        const fadeT = sp.age > sp.streakDur ? (sp.age - sp.streakDur) / sp.fadeDur : 0;
        const alpha = (1 - fadeT) * (1 - fadeT);
        const hx = sp.x1 + (sp.x2 - sp.x1) * headT;
        const hy = sp.y1 + (sp.y2 - sp.y1) * headT;

        const sg = vctx.createLinearGradient(sp.x1, sp.y1, hx, hy);
        sg.addColorStop(0, `rgba(${sp.color}, 0)`);
        sg.addColorStop(0.65, `rgba(${sp.color}, ${alpha * 0.45})`);
        sg.addColorStop(1, `rgba(255, 255, 255, ${alpha})`);
        vctx.strokeStyle = sg;
        vctx.lineWidth = 1.2;
        vctx.lineCap = 'round';
        vctx.beginPath();
        vctx.moveTo(sp.x1, sp.y1);
        vctx.lineTo(hx, hy);
        vctx.stroke();

        if (headT < 1) {
          vctx.fillStyle = `rgba(255, 255, 255, ${alpha})`;
          vctx.beginPath();
          vctx.arc(hx, hy, 1.8, 0, Math.PI * 2);
          vctx.fill();
        }
      }

      // --- Render Fibrous Melted-Polymer Black Smoke Overlay (Subtle Edge Encroachment) ---
      sctx.clearRect(0, 0, W, H);
      for (const f of filaments) {
        const y0 = f.baseY + Math.sin(elapsed * f.speed + f.phase) * f.amp;
        sctx.save();
        sctx.beginPath();
        // Stretched viscous fiber encroaching gently from left/right periphery
        const startX = f.dir > 0 ? -40 : W + 40;
        const reach = W * (0.16 + 0.08 * Math.sin(elapsed * f.speed * 0.7 + f.phase));
        const endX = f.dir > 0 ? reach : W - reach;
        const c1x = startX + (endX - startX) * 0.45;
        const c1y = y0 - Math.cos(elapsed * f.speed * 1.1 + f.phase) * 34;
        const c2x = startX + (endX - startX) * 0.78;
        const c2y = y0 + Math.sin(elapsed * f.speed * 0.9 + f.phase) * 28;
        sctx.moveTo(startX, y0);
        sctx.bezierCurveTo(c1x, c1y, c2x, c2y, endX, y0 + 12);
        sctx.lineWidth = f.width;
        sctx.lineCap = 'round';
        sctx.strokeStyle = 'rgba(1, 2, 3, 0.72)';
        sctx.filter = 'blur(7px)';
        sctx.stroke();

        // Razor-faint grazing light highlight on the melted-polymer fiber edge
        sctx.lineWidth = 0.8;
        sctx.strokeStyle = 'rgba(195, 220, 245, 0.075)';
        sctx.filter = 'blur(1px)';
        sctx.stroke();
        sctx.restore();
      }

      requestAnimationFrame(render);
    }
    requestAnimationFrame(render);
  })();
  </script>
</body>
</html>
