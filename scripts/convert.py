#!/usr/bin/env python3
"""Download VPSDance/ai-proxy-rules global.yaml and split into domain/ipcidr/extra."""

import os
import re
import time
import urllib.request

SOURCE_URLS = [
    "https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/rules/clash/global.yaml",
    "https://cdn.jsdelivr.net/gh/VPSDance/ai-proxy-rules@main/rules/clash/global.yaml",
]


def fetch_source() -> str:
    last_err: Exception | None = None
    for attempt in range(1, 4):
        for url in SOURCE_URLS:
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "ai-rules-mrs-bot/1.0"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    text = resp.read().decode("utf-8")
                    print(f"Fetched {len(text)} bytes from {url}")
                    return text
            except Exception as err:
                print(f"Attempt {attempt} failed for {url}: {err}")
                last_err = err
        time.sleep(3 * attempt)
    raise RuntimeError(f"Failed to fetch global.yaml from all sources: {last_err}")


def main() -> None:
    text = fetch_source()

    domains: list[str] = []
    ips: list[str] = []
    extra: list[str] = []

    for raw in text.splitlines():
        line = raw.strip()
        if not line.startswith("-"):
            continue
        rule = re.sub(r"\s+#.*$", "", line[1:].strip()).strip("'\"")
        if not rule:
            continue
        parts = [p.strip() for p in rule.split(",")]
        if len(parts) < 2:
            continue

        rtype, val = parts[0].upper(), parts[1]
        if rtype == "DOMAIN":
            domains.append(val)
        elif rtype == "DOMAIN-SUFFIX":
            domains.append(f"+.{val}")
        elif rtype in ("IP-CIDR", "IP-CIDR6"):
            ips.append(val)
        else:
            extra.append(rule)

    domains = list(dict.fromkeys(domains))
    ips = list(dict.fromkeys(ips))
    extra = list(dict.fromkeys(extra))

    os.makedirs("build", exist_ok=True)
    os.makedirs("rules", exist_ok=True)

    with open("build/ai_global_domain.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(domains) + ("\n" if domains else ""))

    with open("build/ai_global_ip.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ips) + ("\n" if ips else ""))

    with open("rules/ai_global_extra.yaml", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Classical-only rules from VPSDance/ai-proxy-rules global.yaml\n")
        f.write("# (Rules that cannot be encoded into Mihomo .mrs format)\n")
        f.write("payload:\n")
        for item in extra:
            f.write(f"  - {item}\n")

    print(f"Split complete: domain={len(domains)}, ipcidr={len(ips)}, extra={len(extra)}")


if __name__ == "__main__":
    main()
