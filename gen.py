#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-20"
ACTIVE_SINCE = "2026-10-21"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft GTA6"
SLUG = "Awesome-Craft-GTA6"
TAGLINE = "A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material."
SVG = "craft-gta6.svg"
SVG_ALT = "Pixel-art dusk workshop with a street-map grid, archive drawers and a script bench, labelled CRAFT GTA6"
LEAD = (
    "Rockstar's official Grand Theft Auto VI site states that the game became available worldwide on 19 November 2026 "
    "for PlayStation 5 and Xbox Series X|S. The official product page lists those two platforms only, and does not "
    "announce a PC release or an official Grand Theft Auto VI PC SDK. Any PC date circulating in the press is not a "
    "verified Rockstar fact, and is not treated as one here. This list therefore covers open-source tools for the "
    "existing Grand Theft Auto V and RAGE PC ecosystem that later VI PC tooling may build on, plus community map "
    "research built from official public promotional material. "
    "Rockstar support pages last updated on 15 September 2026 point to the Terms of Service, the Creator Platform "
    "License Agreement (dated 10 September 2026) and the [Mod Guidelines](https://www.rockstargames.com/community-resources/mod-guidelines). "
    "Rockstar states that roleplay servers are allowed through the Creator Platform if they follow those policies. "
    "The Creator Platform License Agreement names FiveM and RedM as Creator Services and requires a valid copy of a Covered Game. "
    "Cheats, trainers and mod menus aimed at official online play, anticheat bypass tools, piracy tools, DRM bypass tools, "
    "leaked source, DMCA-taken-down decompilations such as re3 and reVC, and NSFW mods are not listed. "
    "Closed-source tools such as Script Hook V (distributed from dev-c.com) and OpenIV are not entries. "
    "The alt:V and RAGE Multiplayer cores are not published as open source; only public typings or bridges are listed. "
    "General PC mod managers such as Vortex are listed in Awesome Craft Steam. Every GitHub entry below was checked on 2026-11-20."
)
LICENCE_NOTE = (
    "Read each project licence before you use it. Mixed-licence repositories, non-OSI licences "
    "and projects that depend on proprietary game binaries or closed-source hooks are flagged in the entry text."
)

C = [
    (
        "Script hooks, natives and scripting SDKs",
        None,
        [
            (
                "GTA V Native DB data",
                "alloc8or/gta5-nativedb-data",
                "A database of all Grand Theft Auto V script commands (natives), published strictly for educational purposes. GitHub reports no licence file",
            ),
            (
                "GTA V Natives Documentation",
                "citizenfx/natives",
                "Documentation of Grand Theft Auto V's native function database, used as the source for docs.fivem.net/natives. This repository covers original GTA V natives only, not the CFX namespace. GitHub reports no licence file",
            ),
            (
                "LemonUI",
                "Justalemon/LemonUI",
                "A framework for creating UI systems in Grand Theft Auto V that is compatible with FiveM, RageMP, RagePluginHook, and ScriptHookVDotNet 2 and 3. This snapshot last saw a push on 2026-07-23",
            ),
            (
                "MenuAPI",
                "TomGrobbe/MenuAPI",
                "A C# menu API for FiveM and RedM, designed as a replacement for NativeUI, and used by vMenu. The licence file is LGPL-3.0-or-later",
            ),
            (
                "NativeUI",
                "Guad/NativeUI",
                "A ScriptHookDotNet library for building Rockstar-like menus in Grand Theft Auto V. The README states that NativeUI is deprecated and that existing projects should migrate to LemonUI. This repository is archived. This snapshot last saw a push on 2021-05-28",
            ),
            (
                "Script Hook V .NET",
                "scripthookvdotnet/scripthookvdotnet",
                "An ASI plugin for Grand Theft Auto V, based on Alexander Blade's C++ Script Hook V, that lets you run scripts written in any .NET language in-game. It depends on the closed-source C++ Script Hook V distributed from dev-c.com, which is not listed here",
            ),
        ],
    ),
    (
        "Multiplayer platforms",
        None,
        [
            (
                "cfx-server-data",
                "citizenfx/cfx-server-data",
                "The data repository for Cfx.re servers. The README states that the repository is considered finalized and archived, with relevant parts planned to move into citizenfx/fivem. GitHub reports no licence file",
            ),
            (
                "FiveM",
                "citizenfx/fivem",
                "The source for the Cfx projects, including FiveM, a dual-purpose (single-player and multiplayer) modification framework for the PC version of Grand Theft Auto V Legacy, RedM for Red Dead Redemption 2, and FXServer. Use of this software is subject to the Rockstar Games Creator Platform License Agreement, which is not an OSI licence; the licence file also places some listed directories under the GNU Library General Public License version 2. A valid copy of a Covered Game is required",
            ),
            (
                "RAGE Multiplayer types",
                "ragempcommunity/ragemp-types",
                "Community-driven TypeScript type definitions for RAGE Multiplayer. The RAGE Multiplayer client and server themselves are not published as open source. This snapshot last saw a push on 2026-03-28",
            ),
            (
                "RAGEMP-alt:V bridge",
                "altmp/ragemp-altv-bridge",
                "A bridge that enables a transition from the RAGE Multiplayer platform to alt:V Multiplayer, for JavaScript gamemodes only. The alt:V and RAGE Multiplayer cores are not published as open source. This repository is archived. This snapshot last saw a push on 2025-06-24",
            ),
            (
                "txAdmin",
                "citizenfx/txAdmin",
                "The official FiveM and RedM web panel and in-game menu for managing and monitoring a custom server, including a recipe-based server deployer",
            ),
        ],
    ),
    (
        "Roleplay frameworks and server resources",
        None,
        [
            (
                "ESX Legacy",
                "esx-framework/esx_core",
                "The official monorepo of core resources for ESX Legacy, a FiveM roleplay framework. The monorepo has no top-level licence file; es_extended in the tree is licensed under GPL-3.0",
            ),
            (
                "NPWD",
                "project-error/npwd",
                "A FiveM phone resource written in TypeScript and React, with a monorepo that includes the phone UI and the client and server game scripts. The licence file is GPL-3.0-or-later. This snapshot last saw a push on 2025-03-27",
            ),
            (
                "Ox Framework",
                "overextended/ox",
                "A development framework for FiveM that provides Lua and TypeScript developers with a modular runtime, reusable APIs and UI components, designed to work alongside resources and frameworks including ESX and QBCore. This is the current repository for the project formerly published as ox_lib",
            ),
            (
                "ox_core",
                "overextended/ox_core",
                "A modern FiveM framework for player and vehicle management and persistence",
            ),
            (
                "ox_doorlock",
                "overextended/ox_doorlock",
                "A door-management resource for FiveM, with compatibility for ox_core, ESX, ND Core and Qbox, and the successor to nui_doorlock",
            ),
            (
                "ox_inventory",
                "overextended/ox_inventory",
                "A slot-based inventory system for FiveM, with support for shops, stashes, crafting and vehicle storage",
            ),
            (
                "ox_target",
                "overextended/ox_target",
                "A third-eye interaction system for FiveM and RedM that lets players interact with the world, entities and zones. This snapshot last saw a push on 2026-06-09",
            ),
            (
                "oxmysql",
                "overextended/oxmysql",
                "A FiveM resource for communicating with a MySQL database, using node-mysql2",
            ),
            (
                "pma-voice",
                "AvarianKnight/pma-voice",
                "A voice system designed around the built-in FiveM and RedM Mumble server. This snapshot last saw a push on 2026-06-17",
            ),
            (
                "qb-core",
                "qbcore-framework/qb-core",
                "The core resource of the QBCore FiveM roleplay framework. The companion documentation repository now states that QBCore has withdrawn from other platforms and that a new implementation is being developed privately for Mantle",
            ),
            (
                "qbx_core",
                "qbox-project/qbx_core",
                "A FiveM framework created as a successor to qb-core, with a compatibility bridge for most QB resources, plus built-in multicharacter, multi-job and queue features",
            ),
            (
                "vMenu",
                "TomGrobbe/vMenu",
                "A server-side menu for FiveM, including Grand Theft Auto V Enhanced and Legacy servers, with configuration, permissions, localization and a plugin API. It is for FiveM custom servers, not for official GTA Online. The licence file is GPL-3.0-or-later",
            ),
        ],
    ),
    (
        "RAGE file formats and asset tools",
        None,
        [
            (
                "CodeWalker",
                "dexyfex/CodeWalker",
                "A program for viewing the contents of Grand Theft Auto V RPF archives, including a world view, map files and related RAGE formats. GitHub reports no licence file. This snapshot last saw a push on 2025-04-11",
            ),
            (
                "GTAUtil",
                "gizzdev/gtautil",
                "A command-line utility for working with Grand Theft Auto V game files, including extracting and creating RPF archives and compiling GXT2 data. The project moved here from indilo53/gtautil. GitHub reports no licence file. This snapshot last saw a push on 2023-10-12",
            ),
            (
                "rage-cli",
                "VIRUXE/rage-cli",
                "A command-line tool, written in Rust, for Grand Theft Auto V game files. It opens RPF archives (including encrypted retail archives, given your own game install), inspects and exports resources, and converts maps, models and collision to and from CodeWalker XML. Formerly published as rpf-cli",
            ),
            (
                "rage-toolkit",
                "Carmineos/rage-toolkit",
                "A fork of the discontinued gta-toolkit by Neodymium. The licence file is the MIT licence. This snapshot last saw a push on 2023-11-28",
            ),
            (
                "Sollumz",
                "Sollumz/Sollumz",
                "A Blender plugin to import, export or create Grand Theft Auto V assets, including formats such as YDD, YDR and YFT",
            ),
            (
                "Sollumz I/O",
                "Sollumz/szio",
                "A library for importing and exporting RAGE asset files, also published as the szio Python package",
            ),
        ],
    ),
    (
        "Map, data and community research",
        None,
        [
            (
                "bob74_ipl",
                "Bob74/bob74_ipl",
                "A FiveM resource that fixes holes in the map by loading zones that are not loaded by default, and that can customize story-mode and purchasable interiors",
            ),
            (
                "GTA V data dumps",
                "DurtyFree/gta-v-data-dumps",
                "A collection of extracted Grand Theft Auto V data dumps intended for modding and scripting, auto-generated and in some cases enhanced with the author's research. GitHub reports no licence file. This snapshot last saw a push on 2026-06-09",
            ),
            (
                "gtadb.org",
                "rolux/gtadb.org",
                "Source for gtadb.org, including a collaboratively editable map of landmarks found in Grand Theft Auto and their real-world counterparts. The licence file is MIT for the code, with the README stating that the data is CC BY 4.0",
            ),
            (
                "gtamaplib",
                "rolux/gtamaplib",
                "A mapping and 3D triangulation library for reconstructing a game-world map from promotional screenshots and trailers, developed as a companion to the GTA Landmarks Map. It is a community reconstruction from official public promotional material, not official map data. The licence file is the Unlicense",
            ),
        ],
    ),
    (
        "Loaders and compatibility",
        None,
        [
            (
                "Fusion Fix",
                "ThirteenAG/GTAIV.EFLC.FusionFix",
                "A project that aims to fix issues in Grand Theft Auto IV: The Complete Edition and to add features for modern systems",
            ),
            (
                "Ultimate ASI Loader",
                "ThirteenAG/Ultimate-ASI-Loader",
                "A proxy DLL that loads custom .asi libraries into a game process, used by many Grand Theft Auto PC mods",
            ),
        ],
    ),
    (
        "Learning and documentation",
        None,
        [
            (
                "Cfx LuaLS addon",
                "overextended/fivem-lls-addon",
                "Type definitions and a syntax plugin for writing FiveM and RedM resources (CfxLua) with Lua Language Server, including natives, runtime globals and manifest typing. The earlier CfxLua VS Code extension is discontinued in favour of this addon",
            ),
            (
                "ESX Legacy documentation",
                "esx-framework/esx-legacy-documentation",
                "Source for the ESX Legacy documentation site",
            ),
            (
                "FiveM documentation",
                "citizenfx/fivem-docs",
                "The official FiveM documentation repository, published at docs.fivem.net. GitHub reports no licence file",
            ),
            (
                "FiveM TypeScript boilerplate",
                "overextended/fivem-ts",
                "A template for creating FiveM resources with TypeScript",
            ),
            (
                "Overextended documentation",
                "overextended/overextended.github.io",
                "The official documentation site for Overextended resources, not intended for support. GitHub reports no licence file",
            ),
            (
                "QBCore documentation",
                "qbcore-framework/qb-docs",
                "Documentation that historically covered the QBCore FiveM framework. The README states that QBCore is now the flagship roleplay framework for the Mantle platform, that a new implementation is being developed privately, and that the existing guides cover the previous implementation. GitHub reports no licence file",
            ),
            (
                "Sollumz wiki",
                "Sollumz/wiki",
                "A mirror of the Sollumz GitBook wiki, covering how to use the Blender plugin with CodeWalker. GitHub reports no licence file",
            ),
            (
                "txAdmin recipes",
                "citizenfx/txAdmin-recipes",
                "The official index of popular recipes, also called server templates, shown in the txAdmin setup page, plus the files for the basic-server recipes",
            ),
        ],
    ),
]

INTRO = {
    "Script hooks, natives and scripting SDKs": "Libraries and databases for writing Grand Theft Auto V scripts. Alexander Blade's C++ Script Hook V is closed source and is not an entry; Script Hook V .NET depends on it.\\n",
    "Multiplayer platforms": "Open-source or source-available code for custom multiplayer platforms. FiveM is part of Rockstar's Creator Platform and is licensed under the Creator Platform License Agreement, which is not an OSI licence. The alt:V and RAGE Multiplayer cores are not published as open source; only public typings or bridges are listed. These tools are for custom servers that follow Rockstar's Creator Platform rules, not for official GTA Online.\\n",
    "Roleplay frameworks and server resources": "Frameworks and widely used resources for FiveM custom servers. They are not official Grand Theft Auto VI or GTA Online tools.\\n",
    "RAGE file formats and asset tools": "Tools for reading and writing RAGE archives and asset formats used by Grand Theft Auto V. OpenIV is closed source and is not listed. Several of these tools need a legitimate PC copy of the game to open encrypted retail archives.\\n",
    "Map, data and community research": "Extracted Grand Theft Auto V data, FiveM interior-loading resources, and community map research. GTA VI map entries here are reconstructions from official public promotional screenshots and trailers, not official map data and not material from leaked pre-release builds.\\n",
    "Loaders and compatibility": "Open-source ASI loaders and compatibility fixes. Fusion Fix targets Grand Theft Auto IV, an earlier RAGE title. General PC mod managers such as Vortex are listed in Awesome Craft Steam.\\n",
    "Learning and documentation": "Official and community documentation, type definitions and boilerplates. Some documentation repositories have no licence file; those cases are flagged in the entry text.\\n",
}


RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
