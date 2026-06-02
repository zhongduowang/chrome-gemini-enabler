#!/usr/bin/env python3
"""
Enable "Ask Gemini" (Project Glic) in Google Chrome outside the US
启用 Chrome 的 Ask Gemini（Glic 侧边栏）功能（非美国地区专用）

Usage:
  1. Fully quit Chrome
  2. Run: python3 enable_glic_chrome.py
  3. Restart Chrome

Works on: macOS / Linux / Windows (with minor path adjustments)
"""

import json
import os
import sys
import platform

def get_chrome_dir():
    system = platform.system()
    if system == "Darwin":  # macOS
        return os.path.expanduser("~/Library/Application Support/Google/Chrome")
    elif system == "Linux":
        return os.path.expanduser("~/.config/google-chrome")
    elif system == "Windows":
        return os.path.join(os.environ.get("LOCALAPPDATA", "C:\\Users\\%USERNAME%\\AppData\\Local"),
                           "Google", "Chrome", "User Data")
    else:
        print(f"Unsupported OS: {system}")
        sys.exit(1)

chrome_dir = get_chrome_dir()
local_state_path = os.path.join(chrome_dir, "Local State")

if not os.path.exists(local_state_path):
    print(f"X Chrome config not found at: {local_state_path}")
    print("  Make sure Chrome is installed and has been run at least once.")
    sys.exit(1)

print(f"v Chrome directory: {chrome_dir}")

# ===== 1. Local State (global) =====
with open(local_state_path, 'r') as f:
    d = json.load(f)

# Region spoof to US
d["variations_country"] = "us"
d["variations_permanent_consistency_country"] = ["148.0.7778.216", "us"]
d["variations_safe_seed_permanent_consistency_country"] = "us"
d["variations_safe_seed_session_consistency_country"] = "us"

# Enable Glic feature
d["glic"] = d.get("glic", {})
d["glic"]["launcher_enabled"] = True

# Register experimental flags
experiments = d.setdefault("browser", {}).setdefault("enabled_labs_experiments", [])
for exp in ["glic@1", "glic-actor@1", "glic-actor-autofill@1", "glic-entrypoint-variations@1"]:
    if exp not in experiments:
        experiments.append(exp)

# Mark all profiles as eligible
for prof_data in d.get("profile", {}).get("info_cache", {}).values():
    if isinstance(prof_data, dict):
        prof_data["is_glic_eligible"] = True

with open(local_state_path, 'w') as f:
    json.dump(d, f, indent=2)
print("v Local State updated")

# ===== 2. Per-profile Preferences =====
prefs_updated = 0
for item in sorted(os.listdir(chrome_dir)):
    pref_path = os.path.join(chrome_dir, item, "Preferences")
    if os.path.isfile(pref_path):
        try:
            with open(pref_path, 'r') as f:
                p = json.load(f)

            changed = False

            if p.setdefault("glic", {}).get("glic_eligible") is not True:
                p["glic"]["glic_eligible"] = True
                changed = True

            if p.setdefault("intl", {}).get("accept_languages") != "en-US,en,zh-CN,zh":
                p["intl"]["accept_languages"] = "en-US,en,zh-CN,zh"
                changed = True

            if p.setdefault("intl", {}).get("selected_languages") != "en-US,zh-CN":
                p["intl"]["selected_languages"] = "en-US,zh-CN"
                changed = True

            if changed:
                with open(pref_path, 'w') as f:
                    json.dump(p, f, indent=2)
                prefs_updated += 1
                print(f"  v {item}/Preferences")

        except (json.JSONDecodeError, IOError) as e:
            print(f"  x {item}/Preferences: {e}")

print(f"\nv {prefs_updated} profile(s) updated")
print("\n" + "=" * 50)
print("Done! Now restart Chrome and look for the * Gemini icon")
print("next to the address bar (top right).")
print("=" * 50)
