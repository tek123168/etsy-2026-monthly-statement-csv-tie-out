#!/usr/bin/env python3
"""Tie out Etsy Monthly Statement CSVs using exact integer cents:
separates buyer sales tax, preserves positive fee credits, excludes bank deposits,
and calculates 12%/15% Offsite Ads break-even retail price."""

import csv
import sys
from decimal import Decimal, ROUND_HALF_UP

def parse_cents(raw: str) -> int:
    s = (raw or "").strip().replace("$", "").replace(",", "")
    if not s or s == "--":
        return 0
    return int((Decimal(s) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

def fmt(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    a = abs(cents)
    return f"{sign}${a // 100:,}.{a % 100:02d}"

def breakeven_price_with_offsite_ads(unit_cost: Decimal, desired_profit: Decimal, offsite_rate: Decimal = Decimal("0.15")) -> Decimal:
    # Etsy base fees: 6.5% transaction + 3% payment processing + $0.25 + $0.20 listing
    pct_fees = Decimal("0.065") + Decimal("0.03") + offsite_rate
    fixed_fees = Decimal("0.45")
    return ((unit_cost + desired_profit + fixed_fees) / (Decimal("1") - pct_fees)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def reconcile(csv_path: str) -> None:
    gross = fees = tax = offsite_ads = net = deposits = 0
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            rtype = row["Type"].strip().lower()
            title = row["Title"].strip().lower()
            amt = parse_cents(row["Amount"])
            ft = parse_cents(row["Fees & Taxes"])
            n = parse_cents(row["Net"])
            if rtype == "deposit":
                deposits += 1
                continue
            gross += amt
            net += n
            if rtype == "tax":
                tax += ft
            else:
                fees += ft
                if "offsite ads" in title:
                    offsite_ads += ft
    diff = (gross + fees + tax) - net
    print(f"Gross Sales:      {fmt(gross)}")
    print(f"Fees (net):       {fmt(fees)}  (Offsite Ads: {fmt(offsite_ads)})")
    print(f"Buyer Sales Tax:  {fmt(tax)}")
    print(f"Net Proceeds:     {fmt(net)}  (Deposits excluded: {deposits})")
    print(f"Discrepancy:      {fmt(diff)}")
    be15 = breakeven_price_with_offsite_ads(Decimal("12.00"), Decimal("15.00"), Decimal("0.15"))
    print(f"Example 15% Offsite Ads break-even ($12 COGS + $15 profit): ${be15}")

if __name__ == "__main__":
    reconcile(sys.argv[1] if len(sys.argv) > 1 else "sample_etsy_statement_2026_11.csv")
