"""Patch staged G.A.Y.S. scripts (cp1251) for xrRazom co-op compatibility and extra options."""
import sys
from pathlib import Path


def patch_inv_rework(gamedata_dir: Path) -> None:
    path = gamedata_dir / "scripts" / "gp_inv_rework.script"
    if not path.is_file():
        raise SystemExit(f"Missing {path}")

    raw = path.read_bytes()
    text = raw.decode("cp1251")
    eol = "\r\n" if "\r\n" in text else "\n"

    # 1. Remove duplicate inv_on_button_x() call inside x_hold_tap() (C++ runX() already calls it right after).
    old_tap = eol.join([
        "    if had and not src.in_sheet then",
        "        capture_props_source(get_gui())",
        "        if gp_bridge and type(gp_bridge.inv_on_button_x) == \"function\" then",
        "            pcall(gp_bridge.inv_on_button_x)",
        "        end",
        "    end",
    ])
    new_tap = eol.join([
        "    if had and not src.in_sheet then",
        "        capture_props_source(get_gui())",
        "        -- C++ GamepadContextDispatcher calls runX() -> gp_bridge.inv_on_button_x() immediately after x_hold_tap().",
        "    end",
    ])
    if old_tap in text:
        text = text.replace(old_tap, new_tap, 1)
    elif "-- C++ GamepadContextDispatcher calls runX()" not in text:
        raise SystemExit("Could not locate x_hold_tap() duplicate inv_on_button_x() block")

    # 2. Skip xrRazom co-op xrr_send_to_* entries in Hold-X x_entry_tier() so Hold-X never gifts items.
    old_tier = eol.join([
        "    local id = tostring(e.id)",
        "    if X_STD_SKIP[id] then return nil end",
    ])
    new_tier = eol.join([
        "    local id = tostring(e.id)",
        "    if X_STD_SKIP[id] or id:sub(1, 12) == \"xrr_send_to_\" then return nil end",
    ])
    if old_tier in text:
        text = text.replace(old_tier, new_tier, 1)
    elif "xrr_send_to_" not in text:
        raise SystemExit("Could not locate x_entry_tier() X_STD_SKIP line")

    path.write_bytes(text.encode("cp1251"))
    print(f"Patched {path} OK")


def patch_ui_gp_native(gamedata_dir: Path) -> None:
    path = gamedata_dir / "scripts" / "ui_gp_native.script"
    if not path.is_file():
        raise SystemExit(f"Missing {path}")

    raw = path.read_bytes()
    text = raw.decode("cp1251")
    eol = "\r\n" if "\r\n" in text else "\n"

    # 1. Fallback labels (RU + EN) for Aim (LT) Hold/Toggle option.
    if "ui_gp_oth_aim_mode" not in text:
        old_ru = '    ui_gp_oth_crouch_mode = "\\207\\240\\232\\241\\229\\228",'
        new_ru = eol.join([
            old_ru,
            '    ui_gp_oth_aim_mode = "\\207\\240\\232\\246\\229\\235 (LT)",',
            '    ui_gp_n_desc_aim = "\\211\\228\\229\\240\\230\\232\\226\\224\\242\\252 LT \\228\\235\\255 \\239\\240\\232\\246\\229\\235\\224 \\232\\235\\232 \\237\\224\\230\\224\\242\\252 LT \\228\\235\\255 \\239\\229\\240\\229\\234\\235\\254\\247\\229\\237\\232\\255.",',
        ])
        if old_ru not in text:
            raise SystemExit("Could not locate RU ui_gp_oth_crouch_mode fallback")
        text = text.replace(old_ru, new_ru, 1)

        old_en = '    ui_gp_oth_crouch_mode        = "Crouch",'
        new_en = eol.join([
            old_en,
            '    ui_gp_oth_aim_mode           = "Aim (LT)",',
            '    ui_gp_n_desc_aim             = "Hold LT to aim, or press LT to toggle aiming on/off (gp_aim_toggle).",',
        ])
        if old_en not in text:
            raise SystemExit("Could not locate EN ui_gp_oth_crouch_mode fallback")
        text = text.replace(old_en, new_en, 1)

    # 2. GAMEPLAY_SPECS entry in btn_behavior group (idx = 17 so existing 1..16 stay unchanged).
    if 'id = "aim_mode"' not in text:
        old_spec = eol.join([
            '    { idx = 2, group = "btn_behavior", id = "sprint_mode", kind = "step", def = true,',
            '      label_id = "ui_gp_oth_sprint_mode", desc_id = "ui_gp_n_desc_sprint",',
            '      options = { { val = true, label_id = "ui_gp_oth_mode_toggle" }, { val = false, label_id = "ui_gp_oth_mode_hold" } } },',
        ])
        new_spec = old_spec + eol + eol.join([
            '    { idx = 17, group = "btn_behavior", id = "aim_mode", kind = "step", def = false,',
            '      label_id = "ui_gp_oth_aim_mode", desc_id = "ui_gp_n_desc_aim",',
            '      options = { { val = false, label_id = "ui_gp_oth_mode_hold" }, { val = true, label_id = "ui_gp_oth_mode_toggle" } } },',
        ])
        if old_spec not in text:
            raise SystemExit("Could not locate sprint_mode entry in GAMEPLAY_SPECS")
        text = text.replace(old_spec, new_spec, 1)

    # 3. Default state
    if "aim_mode = false," not in text:
        old_def = "        crouch_mode = false, sprint_mode = true, smart_quick_slot = true, ctx_smart_x = true,"
        new_def = "        crouch_mode = false, sprint_mode = true, aim_mode = false, smart_quick_slot = true, ctx_smart_x = true,"
        if old_def not in text:
            raise SystemExit("Could not locate get_default_other_state() defaults")
        text = text.replace(old_def, new_def, 1)

    # 4. Load from engine
    if 'read_con_bool("gp_aim_toggle"' not in text:
        old_load = '    st.sprint_mode = read_con_bool("g_sprint_toggle", "control/general/sprint_toggle", true)'
        new_load = old_load + eol + '    st.aim_mode = read_con_bool("gp_aim_toggle", nil, false)'
        if old_load not in text:
            raise SystemExit("Could not locate load_other_state_from_engine() sprint_mode line")
        text = text.replace(old_load, new_load, 1)

    # 5. Apply to engine
    if 'exec_cmd("gp_aim_toggle "' not in text:
        old_apply = '    exec_cmd("g_sprint_toggle " .. (st.sprint_mode and "1" or "0"))'
        new_apply = old_apply + eol + '    exec_cmd("gp_aim_toggle " .. (st.aim_mode and "1" or "0"))'
        if old_apply not in text:
            raise SystemExit("Could not locate apply_other_to_engine() sprint_mode line")
        text = text.replace(old_apply, new_apply, 1)

    path.write_bytes(text.encode("cp1251"))
    print(f"Patched {path} OK")


def patch_workshop(gamedata_dir: Path) -> None:
    path = gamedata_dir / "scripts" / "gp_workshop.script"
    if not path.is_file():
        raise SystemExit(f"Missing {path}")

    raw = path.read_bytes()
    text = raw.decode("cp1251")

    # Call g:Close() immediately on B in UISleep (or fall through to engine Escape) instead of deferring
    # into st.queue, which can be silently wiped if pad/top_ok flips before the next Update tick.
    old_sleep_b = '        if name == "B" then return field_defer(g, function() g:Close() end) end'
    new_sleep_b = '        if name == "B" then if type(g.Close) == "function" then g:Close() return "used" end return "" end'
    if old_sleep_b in text:
        text = text.replace(old_sleep_b, new_sleep_b, 1)
    elif new_sleep_b not in text:
        raise SystemExit("Could not locate UISleep B handler in gp_workshop.script")

    path.write_bytes(text.encode("cp1251"))
    print(f"Patched {path} OK")


def patch_qaw_emotes(gamedata_dir: Path) -> None:
    path = gamedata_dir / "scripts" / "gp_qaw_patch.script"
    if not path.is_file():
        raise SystemExit(f"Missing {path}")

    raw = path.read_bytes()
    text = raw.decode("cp1251")
    eol = "\r\n" if "\r\n" in text else "\n"

    # When stepping forward (RT) in the LB radial wheel wraps past the last available tab,
    # close the wheel and open xrRazom's Emote Wheel (_G.xrr_open_emote_wheel).
    old_block = eol.join([
        "    for offset = 1, 3 do",
        "        local tab = order[(current - 1 + step * offset) % 3 + 1]",
        "        if is_tab_available(tab) then",
    ])
    new_block = eol.join([
        "    for offset = 1, 3 do",
        "        local idx = (current - 1 + step * offset) % 3 + 1",
        "        local tab = order[idx]",
        "        if is_tab_available(tab) then",
        "            if step > 0 and idx <= current and type(_G.xrr_open_emote_wheel) == \"function\" then",
        "                force_close_all()",
        "                _G.xrr_open_emote_wheel()",
        "                return \"tab:emotes\"",
        "            end",
    ])
    if old_block in text:
        text = text.replace(old_block, new_block, 1)
    elif "_G.xrr_open_emote_wheel" not in text:
        raise SystemExit("Could not locate tab_step() loop in gp_qaw_patch.script")

    path.write_bytes(text.encode("cp1251"))
    print(f"Patched {path} OK")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch_gays_scripts.py <gamedata_dir>")
    gamedata_dir = Path(sys.argv[1])
    patch_inv_rework(gamedata_dir)
    patch_ui_gp_native(gamedata_dir)
    patch_workshop(gamedata_dir)
    patch_qaw_emotes(gamedata_dir)


if __name__ == "__main__":
    main()
