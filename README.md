# Etsy 2026 Monthly Statement CSV Tie-Out & Offsite Ads Repricer

Zero-dependency Python reconciler for Etsy Monthly Statement CSV exports. Uses exact integer cents so gross sales, buyer-paid sales tax, positive fee credits, and 12%/15% Offsite Ads charges reconcile to `$0.00` discrepancy without double-counting bank deposits.

Want to merge multiple months directly in your browser with zero uploads and generate a Schedule C / 1099-K bridge report? Use the free workspace at **[CraftTieOut.com](https://crafttieout.com/)** (free for up to 3 monthly CSVs per session).

## Common Etsy CSV Pitfalls Handled
1. **Deposit rows excluded:** Bank transfers (`Type = Deposit`) never inflate revenue or fees.
2. **Positive fee credits preserved:** Refunded transaction/listing fees remain positive offsets instead of turning into negative expenses.
3. **Offsite Ads isolated:** Matches 12% and 15% Offsite Ads charges across both `Fee` and `Marketing` row types.
4. **Exact integer cents:** Eliminates floating-point penny drift across 12 months of orders.

## Quick Start
```bash
python3 reconcile_etsy_csv.py sample_etsy_statement_2026_11.csv
```

## Free Browser Reconciler & 2027 Repricer
Run the full browser-local studio at **[https://crafttieout.com/](https://crafttieout.com/)**.
