"""Patch staged G.A.Y.S. gp_inv_rework.script (cp1251) for xrRazom co-op compatibility."""
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch_gays_scripts.py <gamedata_dir>")
    path = Path(sys.argv[1]) / "scripts" / "gp_inv_rework.script"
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


if __name__ == "__main__":
    main()
