#!/usr/bin/env python3
import csv
import re
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal, ROUND_FLOOR
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(relative):
    with (ROOT / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def close_enough(actual, expected, tolerance=Decimal("0.011")):
    return abs(Decimal(actual) - Decimal(expected)) <= tolerance


def verify_power_budget():
    rows = read_csv("docs/power-budget.csv")
    for row in rows:
        output = Decimal(row["output_power_w"])
        efficiency = Decimal(row["assumed_efficiency"])
        auxiliary = Decimal(row["auxiliary_power_w"])
        expected_input = output / efficiency + auxiliary
        expected_current = expected_input / Decimal("20")
        assert close_enough(row["calculated_input_power_w"], expected_input), row
        assert close_enough(row["input_current_at_20v_a"], expected_current), row
    return len(rows)


def verify_pdo_policy():
    rows = read_csv("docs/pdo-policy.csv")
    step = Decimal("0.05")
    maximum = Decimal("3")
    for row in rows:
        power = Decimal(row["power_limit_w"])
        voltage = Decimal(row["profile_voltage_v"])
        expected = min(maximum, (power / voltage / step).to_integral_value(rounding=ROUND_FLOOR) * step)
        actual = Decimal(row["current_limit_a"])
        assert actual == expected, (row, expected)
        assert close_enough(row["profile_power_w"], actual * voltage, Decimal("0.001")), row
        if voltage == Decimal("20"):
            assert row["profile_status"] == "bypass_unvalidated", row
    return len(rows)


def verify_bom(relative, prefix):
    rows = read_csv(relative)
    ids = [row["id"] for row in rows]
    assert len(ids) == len(set(ids)), relative
    assert all(item.startswith(prefix) for item in ids), relative
    for row in rows:
        assert row["quantity"], row
        assert row["status"], row
        if row.get("unit_price") == "TBD":
            assert row.get("currency") == "TBD", row
    return len(rows)


def verify_local_links():
    pattern = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    checked = 0
    for source in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "hardware").glob("*.md")), *sorted((ROOT / "firmware").glob("*.md"))]:
        text = source.read_text(encoding="utf-8")
        for target in pattern.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (source.parent / target).resolve()
            assert resolved.exists(), f"{source.relative_to(ROOT)} -> {target}"
            checked += 1
    return checked


def verify_svg():
    files = sorted((ROOT / "docs" / "diagrams").glob("*.svg"))
    for file in files:
        ET.parse(file)
    return len(files)


def main():
    checks = {
        "power budget rows": verify_power_budget(),
        "PDO rows": verify_pdo_policy(),
        "custom BOM rows": verify_bom("docs/bom.csv", "C"),
        "evaluation BOM rows": verify_bom("docs/evaluation-bom.csv", "E"),
        "local links": verify_local_links(),
        "SVG diagrams": verify_svg(),
    }
    for name, count in checks.items():
        print(f"PASS {name}: {count}")
    print("PASS source verification only; no hardware or firmware validation was performed")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
