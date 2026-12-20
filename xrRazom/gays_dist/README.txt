================================================================================
xrRazom Co-op + G.A.Y.S. Native Gamepad (Winlator / Direct-IP Build)
================================================================================

OVERVIEW
--------
This all-in-one package combines:
  1. xrRazom (develop-mt) co-op networking in standalone Direct-IP / LAN mode
     (built with XRR_NO_STEAM - no Steam client or steam_api64.dll required).
  2. Gamepad At Your Service (G.A.Y.S. v0.3.2) compiled natively into the
     engine (SDL3 3.4.18) - no gp_universal.dll hook DLL needed.
  3. Winlator / Wine fixes:
     - Non-exclusive DirectInput mouse so Wine/Winlator cursor isn't locked
     - Wine focus/SetCursorPos guards so virtual/touch cursor doesn't snap back
     - Instant KBM handback on key/click/wheel (never locked into gamepad_only)
     - Clean exit on quit / Exit to Windows (Device.RequestQuit())
     - On-screen keyboard (gp_osk) never auto-opens on mouse/keyboard clicks


WHAT IS INCLUDED
----------------
  bin\
    AnomalyDX11AVX.exe          - DirectX 11 (AVX) engine executable
    AnomalyDX11.exe             - DirectX 11 (non-AVX, recommended if Box64/AVX
                                  causes issues on Winlator)
    AnomalyDX9.exe              - DirectX 9 engine executable (lighter, no DLSS)
    SDL3.dll                    - SDL 3.4.18 runtime required by all 3 exes
    GameNetworkingSockets.dll   - Valve GNS v1.5.1 runtime for Direct-IP co-op
    sl.*.dll, nvngx_dlss.dll    - Streamline/DLSS DLLs required by DX11/DX11-AVX
    licenses\                   - Third-party license notices
  gamedata\
    Merged xrRazom + G.A.Y.S. v0.3.2 scripts, configs, strings, and UI textures.
  fomod\
    Mod Organizer 2 (MO2) FOMOD installer metadata.
  License.txt, NOTICE.txt, LICENSE-GAYS.md, CREDITS-GAYS.md


REQUIREMENTS & COMPATIBLE MODS
------------------------------
Required:
  - S.T.A.L.K.E.R. Anomaly 1.5.3 (clean base install)
  - Mod Configuration Menu (MCM) - required for xrRazom & G.A.Y.S. option menus
  - Visual C++ 2015-2022/2026 x64 Redistributable (or Winlator Wine prefix
    with up-to-date vcruntime140.dll / vcruntime140_1.dll / msvcp140.dll)

Important for Co-op (Host & Peer):
  - Both host and peer MUST run executables from this EXACT SAME build tag
    (different build tags will fail the co-op handshake). Each player can pick
    AnomalyDX11AVX.exe, AnomalyDX11.exe, or AnomalyDX9.exe from this archive.
  - Both players need identical modlists/load orders (keep xrRazom + G.A.Y.S.
    at the bottom of your MO2 load order).

Do NOT use alongside this package:
  - G.A.Y.S. Universal DLLs (gamedata\plugins\win64\gp_universal.dll or
    gamedata\plugins\win64\SDL3.dll) - delete/disable them if upgrading.
  - Separate G.A.Y.S. .exe replacements (this build already includes G.A.Y.S.).
  - Steam Input / DS4Windows / reWASD / x360ce mapping the same controller to
    KBM simultaneously (causes double input; use XInput mode only in Winlator).


INSTALLING WITH MOD ORGANIZER 2 (MO2)
-------------------------------------
1. Drag this .zip into Mod Organizer 2 and follow the FOMOD wizard to install
   gamedata\ as a mod, then enable it and move it to the VERY BOTTOM of your
   left-pane load order.
2. Open the .zip manually and copy everything inside bin\ into your actual
   <Anomaly>\bin\ folder (overwriting existing files; back up your original
   .exes first if you want to roll back later).
3. In MO2, set the launch executable to AnomalyDX11AVX.exe, AnomalyDX11.exe,
   or AnomalyDX9.exe inside <Anomaly>\bin\.
4. If upgrading from G.A.Y.S. Universal:
   - Delete gamedata\plugins\win64\gp_universal.dll and SDL3.dll (if present).
   - Delete <Anomaly>\appdata\gamepad\profile.ltx so clean native bindings are
     generated (otherwise Select/Back tap & hold can misbehave).


MANUAL INSTALL (WITHOUT MO2)
----------------------------
1. Back up <Anomaly>\bin\AnomalyDX*.exe.
2. Remove any old gamedata\plugins\win64\gp_universal.dll and SDL3.dll, and
   delete any old <Anomaly>\appdata\gamepad\profile.ltx from Universal.
3. Extract bin\ and gamedata\ from this archive directly into <Anomaly>\.


WINLATOR & CONTROLS TIPS
------------------------
- Set Winlator's controller mode to XInput only (no duplicate KBM bindings).
- Default View/Select (Back) button:
  - Tap (< 300 ms): Open/close Inventory
  - Hold (>= 300 ms): Open 2D PDA
- On-Screen Keyboard (gp_osk) never auto-opens on mouse/keyboard clicks. To
  disable gp_osk completely, open console (~) and run:
    gp_osk_enabled 0
    cfg_save
- Press R3 on any unsupported custom mod window to toggle the analog cursor.


UNINSTALL / ROLLBACK
--------------------
Saves (.scop / .scoc) contain no G.A.Y.S. data.
1. Disable/remove the mod in MO2 (or remove the extracted gamedata\ files).
2. Restore your backed-up AnomalyDX*.exe files into <Anomaly>\bin\ and delete
   <Anomaly>\bin\SDL3.dll.
3. Optionally delete <Anomaly>\appdata\gamepad\.


LICENSES & CREDITS
------------------
Non-commercial distribution only, subject to GSC Game World's X-Ray Engine
license (License.txt).
  - X-Ray Engine / Anomaly / xray-monolith: GSC Game World, Anomaly Team,
    themrdemonized, OpenXRay contributors.
  - xrRazom co-op: Riabkov/xray-monolith-xrRazom (License.txt, NOTICE.txt).
  - G.A.Y.S. gamepad layer: oesoy1/G.A.Y.S.-Supports-All-Exes (MIT for original
    scripts/configs/glyphs/standalone C++ modules, subject to GSC terms;
    see LICENSE-GAYS.md and CREDITS-GAYS.md).
  - SDL3 (zlib), GameNetworkingSockets v1.5.1 (BSD 3-Clause; see bin\licenses\).
================================================================================
