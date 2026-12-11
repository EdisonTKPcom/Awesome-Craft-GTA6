<div align="center">

# Awesome Craft GTA6 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.

<img src="assets/craft-gta6.svg" alt="Pixel-art dusk workshop with a street-map grid, archive drawers and a script bench, labelled CRAFT GTA6" width="100%">

![Tools](https://img.shields.io/badge/tools-43-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-22.4k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-GTA6?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-GTA6?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6/commits/main)

</div>

Rockstar's official Grand Theft Auto VI site states that the game became available worldwide on 19 November 2026 for PlayStation 5 and Xbox Series X|S. The official product page lists those two platforms only, and does not announce a PC release or an official Grand Theft Auto VI PC SDK. Any PC date circulating in the press is not a verified Rockstar fact, and is not treated as one here. This list therefore covers open-source tools for the existing Grand Theft Auto V and RAGE PC ecosystem that later VI PC tooling may build on, plus community map research built from official public promotional material. Rockstar support pages last updated on 15 September 2026 point to the Terms of Service, the Creator Platform License Agreement (dated 10 September 2026) and the [Mod Guidelines](https://www.rockstargames.com/community-resources/mod-guidelines). Rockstar states that roleplay servers are allowed through the Creator Platform if they follow those policies. The Creator Platform License Agreement names FiveM and RedM as Creator Services and requires a valid copy of a Covered Game. Cheats, trainers and mod menus aimed at official online play, anticheat bypass tools, piracy tools, DRM bypass tools, leaked source, DMCA-taken-down decompilations such as re3 and reVC, and NSFW mods are not listed. Closed-source tools such as Script Hook V (distributed from dev-c.com) and OpenIV are not entries. The alt:V and RAGE Multiplayer cores are not published as open source; only public typings or bridges are listed. General PC mod managers such as Vortex are listed in Awesome Craft Steam. Every GitHub entry below was checked on 2026-11-20.

## Contents

- [Dashboard](#dashboard)
- [Script hooks, natives and scripting SDKs](#script-hooks-natives-and-scripting-sdks)
- [Multiplayer platforms](#multiplayer-platforms)
- [Roleplay frameworks and server resources](#roleplay-frameworks-and-server-resources)
- [RAGE file formats and asset tools](#rage-file-formats-and-asset-tools)
- [Map, data and community research](#map-data-and-community-research)
- [Loaders and compatibility](#loaders-and-compatibility)
- [Learning and documentation](#learning-and-documentation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">43</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">22.4k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">15.8k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">23/43</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-20. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-20. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-20. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">22.4k</span>) and combined forks (<span class="ev-est">15.8k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (43 of 43 entries for stars, 43 of 43 for forks).
- Pushed in the last 30 days (<span class="ev-est">23/43</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-21. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>FiveM</b></td><td>Multiplayer platforms</td><td align="right"><span class="ev-fact">4.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Fusion Fix</b></td><td>Loaders and compatibility</td><td align="right"><span class="ev-fact">3.6k</span></td><td><code>█████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Ultimate ASI Loader</b></td><td>Loaders and compatibility</td><td align="right"><span class="ev-fact">2.5k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">4</td><td><b>Script Hook V .NET</b></td><td>Script hooks, natives and scripting SDKs</td><td align="right"><span class="ev-fact">1.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">5</td><td><b>GTA V data dumps</b></td><td>Map, data and community research</td><td align="right"><span class="ev-fact">1.1k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">6</td><td><b>txAdmin</b></td><td>Multiplayer platforms</td><td align="right"><span class="ev-fact">939</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>CodeWalker</b></td><td>RAGE file formats and asset tools</td><td align="right"><span class="ev-fact">774</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>qb-core</b></td><td>Roleplay frameworks and server resources</td><td align="right"><span class="ev-fact">747</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>Sollumz</b></td><td>RAGE file formats and asset tools</td><td align="right"><span class="ev-fact">681</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>GTA V Natives Documentation</b></td><td>Script hooks, natives and scripting SDKs</td><td align="right"><span class="ev-fact">666</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Script hooks, natives and scripting SDKs" : 2931
    "Multiplayer platforms" : 5789
    "Roleplay frameworks and server resources" : 4300
    "RAGE file formats and asset tools" : 1574
    "Map, data and community research" : 1424
    "Loaders and compatibility" : 6039
    "Learning and documentation" : 328
```

### Licences

![MIT](https://img.shields.io/badge/MIT-14-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-11-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-6-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-6-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-3-64748b?style=flat-square) ![Unlicense](https://img.shields.io/badge/Unlicense-2-64748b?style=flat-square) ![Zlib](https://img.shields.io/badge/Zlib-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences and projects that depend on proprietary game binaries or closed-source hooks are flagged in the entry text.

## Script hooks, natives and scripting SDKs

Libraries and databases for writing Grand Theft Auto V scripts. Alexander Blade's C++ Script Hook V is closed source and is not an entry; Script Hook V .NET depends on it.\n
- [GTA V Native DB data](https://github.com/alloc8or/gta5-nativedb-data) - A database of all Grand Theft Auto V script commands (natives), published strictly for educational purposes. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/alloc8or/gta5-nativedb-data?style=flat-square&label=%E2%AD%90)
- [GTA V Natives Documentation](https://github.com/citizenfx/natives) - Documentation of Grand Theft Auto V's native function database, used as the source for docs.fivem.net/natives. This repository covers original GTA V natives only, not the CFX namespace. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/citizenfx/natives?style=flat-square&label=%E2%AD%90)
- [LemonUI](https://github.com/LemonUIbyLemon/LemonUI) - A framework for creating UI systems in Grand Theft Auto V that is compatible with FiveM, RageMP, RagePluginHook, and ScriptHookVDotNet 2 and 3. This snapshot last saw a push on 2026-07-23. ![Stars](https://img.shields.io/github/stars/LemonUIbyLemon/LemonUI?style=flat-square&label=%E2%AD%90)
- [MenuAPI](https://github.com/TomGrobbe/MenuAPI) - A C# menu API for FiveM and RedM, designed as a replacement for NativeUI, and used by vMenu. The licence file is LGPL-3.0-or-later. ![Stars](https://img.shields.io/github/stars/TomGrobbe/MenuAPI?style=flat-square&label=%E2%AD%90)
- [NativeUI](https://github.com/Guad/NativeUI) - A ScriptHookDotNet library for building Rockstar-like menus in Grand Theft Auto V. The README states that NativeUI is deprecated and that existing projects should migrate to LemonUI. This repository is archived. This snapshot last saw a push on 2021-05-28. ![Stars](https://img.shields.io/github/stars/Guad/NativeUI?style=flat-square&label=%E2%AD%90)
- [Script Hook V .NET](https://github.com/scripthookvdotnet/scripthookvdotnet) - An ASI plugin for Grand Theft Auto V, based on Alexander Blade's C++ Script Hook V, that lets you run scripts written in any .NET language in-game. It depends on the closed-source C++ Script Hook V distributed from dev-c.com, which is not listed here. ![Stars](https://img.shields.io/github/stars/scripthookvdotnet/scripthookvdotnet?style=flat-square&label=%E2%AD%90)

## Multiplayer platforms

Open-source or source-available code for custom multiplayer platforms. FiveM is part of Rockstar's Creator Platform and is licensed under the Creator Platform License Agreement, which is not an OSI licence. The alt:V and RAGE Multiplayer cores are not published as open source; only public typings or bridges are listed. These tools are for custom servers that follow Rockstar's Creator Platform rules, not for official GTA Online.\n
- [cfx-server-data](https://github.com/citizenfx/cfx-server-data) - The data repository for Cfx.re servers. The README states that the repository is considered finalized and archived, with relevant parts planned to move into citizenfx/fivem. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/citizenfx/cfx-server-data?style=flat-square&label=%E2%AD%90)
- [FiveM](https://github.com/citizenfx/fivem) - The source for the Cfx projects, including FiveM, a dual-purpose (single-player and multiplayer) modification framework for the PC version of Grand Theft Auto V Legacy, RedM for Red Dead Redemption 2, and FXServer. Use of this software is subject to the Rockstar Games Creator Platform License Agreement, which is not an OSI licence; the licence file also places some listed directories under the GNU Library General Public License version 2. A valid copy of a Covered Game is required. ![Stars](https://img.shields.io/github/stars/citizenfx/fivem?style=flat-square&label=%E2%AD%90)
- [RAGE Multiplayer types](https://github.com/ragempcommunity/ragemp-types) - Community-driven TypeScript type definitions for RAGE Multiplayer. The RAGE Multiplayer client and server themselves are not published as open source. This snapshot last saw a push on 2026-03-28. ![Stars](https://img.shields.io/github/stars/ragempcommunity/ragemp-types?style=flat-square&label=%E2%AD%90)
- [RAGEMP-alt:V bridge](https://github.com/altmp/ragemp-altv-bridge) - A bridge that enables a transition from the RAGE Multiplayer platform to alt:V Multiplayer, for JavaScript gamemodes only. The alt:V and RAGE Multiplayer cores are not published as open source. This repository is archived. This snapshot last saw a push on 2025-06-24. ![Stars](https://img.shields.io/github/stars/altmp/ragemp-altv-bridge?style=flat-square&label=%E2%AD%90)
- [txAdmin](https://github.com/citizenfx/txAdmin) - The official FiveM and RedM web panel and in-game menu for managing and monitoring a custom server, including a recipe-based server deployer. ![Stars](https://img.shields.io/github/stars/citizenfx/txAdmin?style=flat-square&label=%E2%AD%90)

## Roleplay frameworks and server resources

Frameworks and widely used resources for FiveM custom servers. They are not official Grand Theft Auto VI or GTA Online tools.\n
- [ESX Legacy](https://github.com/esx-framework/esx_core) - The official monorepo of core resources for ESX Legacy, a FiveM roleplay framework. The monorepo has no top-level licence file; es_extended in the tree is licensed under GPL-3.0. ![Stars](https://img.shields.io/github/stars/esx-framework/esx_core?style=flat-square&label=%E2%AD%90)
- [fivem-fxmanifest-lint](https://github.com/rpScripts/fivem-fxmanifest-lint) - MIT-licensed CLI that validates FiveM resource manifests without executing Lua, with a companion [browser validator](https://rpscripts.net/tools/fxmanifest-generator/). ![Stars](https://img.shields.io/github/stars/rpScripts/fivem-fxmanifest-lint?style=flat-square&label=%E2%AD%90)
- [NPWD](https://github.com/project-error/npwd) - A FiveM phone resource written in TypeScript and React, with a monorepo that includes the phone UI and the client and server game scripts. The licence file is GPL-3.0-or-later. This snapshot last saw a push on 2025-03-27. ![Stars](https://img.shields.io/github/stars/project-error/npwd?style=flat-square&label=%E2%AD%90)
- [Ox Framework](https://github.com/overextended/ox) - A development framework for FiveM that provides Lua and TypeScript developers with a modular runtime, reusable APIs and UI components, designed to work alongside resources and frameworks including ESX and QBCore. This is the current repository for the project formerly published as ox_lib. ![Stars](https://img.shields.io/github/stars/overextended/ox?style=flat-square&label=%E2%AD%90)
- [ox_core](https://github.com/overextended/ox_core) - A modern FiveM framework for player and vehicle management and persistence. ![Stars](https://img.shields.io/github/stars/overextended/ox_core?style=flat-square&label=%E2%AD%90)
- [ox_doorlock](https://github.com/overextended/ox_doorlock) - A door-management resource for FiveM, with compatibility for ox_core, ESX, ND Core and Qbox, and the successor to nui_doorlock. ![Stars](https://img.shields.io/github/stars/overextended/ox_doorlock?style=flat-square&label=%E2%AD%90)
- [ox_inventory](https://github.com/overextended/ox_inventory) - A slot-based inventory system for FiveM, with support for shops, stashes, crafting and vehicle storage. ![Stars](https://img.shields.io/github/stars/overextended/ox_inventory?style=flat-square&label=%E2%AD%90)
- [ox_target](https://github.com/overextended/ox_target) - A third-eye interaction system for FiveM and RedM that lets players interact with the world, entities and zones. This snapshot last saw a push on 2026-06-09. ![Stars](https://img.shields.io/github/stars/overextended/ox_target?style=flat-square&label=%E2%AD%90)
- [oxmysql](https://github.com/overextended/oxmysql) - A FiveM resource for communicating with a MySQL database, using node-mysql2. ![Stars](https://img.shields.io/github/stars/overextended/oxmysql?style=flat-square&label=%E2%AD%90)
- [pma-voice](https://github.com/AvarianKnight/pma-voice) - A voice system designed around the built-in FiveM and RedM Mumble server. This snapshot last saw a push on 2026-06-17. ![Stars](https://img.shields.io/github/stars/AvarianKnight/pma-voice?style=flat-square&label=%E2%AD%90)
- [qb-core](https://github.com/qbcore-fivem/qb-core) - The core resource of the QBCore FiveM roleplay framework. The companion documentation repository now states that QBCore has withdrawn from other platforms and that a new implementation is being developed privately for Mantle. ![Stars](https://img.shields.io/github/stars/qbcore-fivem/qb-core?style=flat-square&label=%E2%AD%90)
- [qbx_core](https://github.com/qbox-project/qbx_core) - A FiveM framework created as a successor to qb-core, with a compatibility bridge for most QB resources, plus built-in multicharacter, multi-job and queue features. ![Stars](https://img.shields.io/github/stars/qbox-project/qbx_core?style=flat-square&label=%E2%AD%90)
- [vMenu](https://github.com/TomGrobbe/vMenu) - A server-side menu for FiveM, including Grand Theft Auto V Enhanced and Legacy servers, with configuration, permissions, localization and a plugin API. It is for FiveM custom servers, not for official GTA Online. The licence file is GPL-3.0-or-later. ![Stars](https://img.shields.io/github/stars/TomGrobbe/vMenu?style=flat-square&label=%E2%AD%90)

## RAGE file formats and asset tools

Tools for reading and writing RAGE archives and asset formats used by Grand Theft Auto V. OpenIV is closed source and is not listed. Several of these tools need a legitimate PC copy of the game to open encrypted retail archives.\n
- [CodeWalker](https://github.com/dexyfex/CodeWalker) - A program for viewing the contents of Grand Theft Auto V RPF archives, including a world view, map files and related RAGE formats. GitHub reports no licence file. This snapshot last saw a push on 2025-04-11. Stale: last push 2025-04-11, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/dexyfex/CodeWalker?style=flat-square&label=%E2%AD%90)
- [GTAUtil](https://github.com/gizzdev/gtautil) - A command-line utility for working with Grand Theft Auto V game files, including extracting and creating RPF archives and compiling GXT2 data. The project moved here from indilo53/gtautil. GitHub reports no licence file. This snapshot last saw a push on 2023-10-12. Stale: last push 2023-10-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/gizzdev/gtautil?style=flat-square&label=%E2%AD%90)
- [rage-cli](https://github.com/VIRUXE/rage-cli) - A command-line tool, written in Rust, for Grand Theft Auto V game files. It opens RPF archives (including encrypted retail archives, given your own game install), inspects and exports resources, and converts maps, models and collision to and from CodeWalker XML. Formerly published as rpf-cli. ![Stars](https://img.shields.io/github/stars/VIRUXE/rage-cli?style=flat-square&label=%E2%AD%90)
- [rage-toolkit](https://github.com/Carmineos/rage-toolkit) - A fork of the discontinued gta-toolkit by Neodymium. The licence file is the MIT licence. This snapshot last saw a push on 2023-11-28. Stale: last push 2025-09-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Carmineos/rage-toolkit?style=flat-square&label=%E2%AD%90)
- [Sollumz](https://github.com/Sollumz/Sollumz) - A Blender plugin to import, export or create Grand Theft Auto V assets, including formats such as YDD, YDR and YFT. ![Stars](https://img.shields.io/github/stars/Sollumz/Sollumz?style=flat-square&label=%E2%AD%90)
- [Sollumz I/O](https://github.com/Sollumz/szio) - A library for importing and exporting RAGE asset files, also published as the szio Python package. ![Stars](https://img.shields.io/github/stars/Sollumz/szio?style=flat-square&label=%E2%AD%90)

## Map, data and community research

Extracted Grand Theft Auto V data, FiveM interior-loading resources, and community map research. GTA VI map entries here are reconstructions from official public promotional screenshots and trailers, not official map data and not material from leaked pre-release builds.\n
- [bob74_ipl](https://github.com/Bob74/bob74_ipl) - A FiveM resource that fixes holes in the map by loading zones that are not loaded by default, and that can customize story-mode and purchasable interiors. ![Stars](https://img.shields.io/github/stars/Bob74/bob74_ipl?style=flat-square&label=%E2%AD%90)
- [GTA V data dumps](https://github.com/DurtyFree/gta-v-data-dumps) - A collection of extracted Grand Theft Auto V data dumps intended for modding and scripting, auto-generated and in some cases enhanced with the author's research. GitHub reports no licence file. This snapshot last saw a push on 2026-06-09. ![Stars](https://img.shields.io/github/stars/DurtyFree/gta-v-data-dumps?style=flat-square&label=%E2%AD%90)
- [gtadb.org](https://github.com/rolux/gtadb.org) - Source for gtadb.org, including a collaboratively editable map of landmarks found in Grand Theft Auto and their real-world counterparts. The licence file is MIT for the code, with the README stating that the data is CC BY 4.0. ![Stars](https://img.shields.io/github/stars/rolux/gtadb.org?style=flat-square&label=%E2%AD%90)
- [gtamaplib](https://github.com/rolux/gtamaplib) - A mapping and 3D triangulation library for reconstructing a game-world map from promotional screenshots and trailers, developed as a companion to the GTA Landmarks Map. It is a community reconstruction from official public promotional material, not official map data. The licence file is the Unlicense. ![Stars](https://img.shields.io/github/stars/rolux/gtamaplib?style=flat-square&label=%E2%AD%90)

## Loaders and compatibility

Open-source ASI loaders and compatibility fixes. Fusion Fix targets Grand Theft Auto IV, an earlier RAGE title. General PC mod managers such as Vortex are listed in Awesome Craft Steam.\n
- [Fusion Fix](https://github.com/ThirteenAG/GTAIV.EFLC.FusionFix) - A project that aims to fix issues in Grand Theft Auto IV: The Complete Edition and to add features for modern systems. ![Stars](https://img.shields.io/github/stars/ThirteenAG/GTAIV.EFLC.FusionFix?style=flat-square&label=%E2%AD%90)
- [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader) - A proxy DLL that loads custom .asi libraries into a game process, used by many Grand Theft Auto PC mods. ![Stars](https://img.shields.io/github/stars/ThirteenAG/Ultimate-ASI-Loader?style=flat-square&label=%E2%AD%90)

## Learning and documentation

Official and community documentation, type definitions and boilerplates. Some documentation repositories have no licence file; those cases are flagged in the entry text.\n
- [Cfx LuaLS addon](https://github.com/overextended/fivem-lls-addon) - Type definitions and a syntax plugin for writing FiveM and RedM resources (CfxLua) with Lua Language Server, including natives, runtime globals and manifest typing. The earlier CfxLua VS Code extension is discontinued in favour of this addon. ![Stars](https://img.shields.io/github/stars/overextended/fivem-lls-addon?style=flat-square&label=%E2%AD%90)
- [ESX Legacy documentation](https://github.com/esx-framework/esx-legacy-documentation) - Source for the ESX Legacy documentation site. ![Stars](https://img.shields.io/github/stars/esx-framework/esx-legacy-documentation?style=flat-square&label=%E2%AD%90)
- [FiveM documentation](https://github.com/citizenfx/fivem-docs) - The official FiveM documentation repository, published at docs.fivem.net. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/citizenfx/fivem-docs?style=flat-square&label=%E2%AD%90)
- [FiveM TypeScript boilerplate](https://github.com/overextended/fivem-ts) - A template for creating FiveM resources with TypeScript. ![Stars](https://img.shields.io/github/stars/overextended/fivem-ts?style=flat-square&label=%E2%AD%90)
- [Overextended documentation](https://github.com/overextended/overextended.github.io) - The official documentation site for Overextended resources, not intended for support. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/overextended/overextended.github.io?style=flat-square&label=%E2%AD%90)
- [QBCore documentation](https://github.com/qbcore-framework/qb-docs) - Documentation that historically covered the QBCore FiveM framework. The README states that QBCore is now the flagship roleplay framework for the Mantle platform, that a new implementation is being developed privately, and that the existing guides cover the previous implementation. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/qbcore-framework/qb-docs?style=flat-square&label=%E2%AD%90)
- [Sollumz wiki](https://github.com/Sollumz/wiki) - A mirror of the Sollumz GitBook wiki, covering how to use the Blender plugin with CodeWalker. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/Sollumz/wiki?style=flat-square&label=%E2%AD%90)
- [txAdmin recipes](https://github.com/citizenfx/txAdmin-recipes) - The official index of popular recipes, also called server templates, shown in the txAdmin setup page, plus the files for the basic-server recipes. ![Stars](https://img.shields.io/github/stars/citizenfx/txAdmin-recipes?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-GTA6&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-GTA6&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
