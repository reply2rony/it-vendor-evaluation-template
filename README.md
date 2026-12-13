# IT Vendor Evaluation Template

A starter template for comparing IT vendors before a purchase —
hardware suppliers, software vendors, service providers, or support
companies. Each vendor is scored on the same five points, so the
choice is made on evidence, not on whoever called last or offered
the lowest price. A vendor chosen with no record is a vendor nobody
can explain when the service fails.

> **Sample / Demo only.** Every vendor, person, date, score, and
> price in this repo is placeholder example content. It is a learning
> template, not a real evaluation record. Adapt it with your own
> criteria and weights, and never put real staff names, contact
> details, vendor account numbers, or internal system names in it.

## What's inside

| File | What it is |
| --- | --- |
| `it-vendor-evaluation-template.csv` | Vendor evaluation log template (sample rows) |
| `docs/evaluation-guide.md` | How to evaluate an IT vendor, step by step |
| `docs/diagram.png` | Sample vendor evaluation flow diagram (demo) |
| `scripts/evaluation-summary.py` | Starter script: score and rank the vendors |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `it-vendor-evaluation-template.csv` and replace the sample
   rows with your own vendors. Keep the sample rows as a format
   reference or delete them.
2. Read `docs/evaluation-guide.md` and work through the five parts:
   define, score, compare, decide, and review.
3. Run the summary script to see the vendors ranked by their
   weighted score:

   ```bash
   python3 scripts/evaluation-summary.py it-vendor-evaluation-template.csv
   python3 scripts/evaluation-summary.py it-vendor-evaluation-template.csv --weights 30 25 20 15 10
   ```

4. No vendor is chosen on price alone. If a vendor cannot be
   scored on all five points, the evaluation is not finished —
   and a vendor with no evidence is a guess, not a decision.

## The five points (in brief)

1. **Price** — the total cost, not only the headline price.
   Delivery, setup, training, and renewal are part of the price.
2. **Quality** — does the product or service do what is needed,
   reliably, with the specification the team asked for?
3. **Support** — how fast and how well does the vendor help when
   something goes wrong? Support that cannot be reached is not
   support.
4. **Delivery** — does the vendor deliver on time, complete, and
   undamaged? A late delivery is a cost, not an apology.
5. **Security** — does the vendor protect the team's data and
   follow basic security practice? A cheap vendor that leaks data
   is the most expensive vendor of all.

## License

MIT — see `LICENSE`.
