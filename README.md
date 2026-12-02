# Network Troubleshooting Guide

A starter learning template for working through network faults
the way a small IT team does: start at the bottom of the stack
and work up — cable and port, link and address, gateway and
DNS, then the service port, the firewall, and the application —
and write down every step so the next person starts from the
log, not from zero. It comes with a starter script that
summarises the checklist and flags the steps that need
attention. It is a learning template with fictional sample data
only. It is not a production tool, it makes no claim about any
real organisation, and it contains no real company data and no
invented metrics.

## What it is

- `docs/network-troubleshooting-guide.md` — the guide: why
  bottom-up troubleshooting works, the six layers, the four
  statuses, how to work the list, and the checks that catch
  real mistakes.
- `network-troubleshooting-guide.csv` — a small fictional
  sample checklist: 14 made-up steps across six layers, so you
  can run the script and see the shape of the output.
- `scripts/troubleshoot-summary.py` — a starter Python script
  that reads a CSV in the sample shape and prints the counts
  by status and by layer, the completion percentage, the
  overdue steps, the steps due within 14 and 30 days, and the
  high-priority steps that are not done yet. Labelled a
  starter learning template; it is not a production tool.

## How to use

1. Read `docs/network-troubleshooting-guide.md` first — it
   explains the layers and how to work the list in order.
2. Run the script on the sample data:

```bash
python3 scripts/troubleshoot-summary.py network-troubleshooting-guide.csv --as-of 2026-12-02
```

3. Copy the sample CSV, replace the sample rows with your own
   troubleshooting steps for your own network, and re-run the
   script to see your own overdue and upcoming steps. Never
   put real system names, real server names, IP addresses, or
   credentials in the file.
4. Do the high-priority open steps first, in due-date order —
   and clear the overdue list before it grows.

## What the sample output looks like

Running the script on the sample file, with the reference date
2026-12-02, gives, for the 14 fictional steps:

- By status: Not started 6, Done 5, In progress 3
- Done: 5 of 14 applicable steps (36%)
- By layer: Network 4, Physical 2, Link 2, Transport 2,
  Application 2, Documentation 2
- Overdue: none
- Due within 14 days: N04 — Ping an outside address by IP
  number (2026-12-03, in 1 day, High), N05 — Test DNS by
  resolving a public name (2026-12-04, in 2 days, High), N06
  — Check the switch port and VLAN assignment (2026-12-05, in
  3 days, Medium), N07 — Check the DHCP scope for free
  addresses (2026-12-06, in 4 days, Medium), N08 — Test the
  application port with a simple connection check (2026-12-07,
  in 5 days, High), N09 — Check the firewall rule for the
  service (2026-12-09, in 7 days, Medium), N11 — Check the
  proxy or VPN settings on the device (2026-12-12, in 10 days,
  Low), N13 — Compare with a known-good device on the same
  network (2026-12-15, in 13 days, Medium)
- Due within 30 days adds: N14 — Escalate with the log if the
  fault is still open (2026-12-18, in 16 days, Medium)
- High priority and not done yet: N04 (due 2026-12-03, In
  progress), N05 (due 2026-12-04, In progress), N08 (due
  2026-12-07, Not started)

Those numbers come from the fictional sample rows in the CSV,
not from any real organisation. Recount them yourself with the
script — that is the point of the exercise.

## Sample / Demo notice

All steps, dates, and owners in this repo are fictional
samples for learning. The diagram in `docs/diagram.png` is a
locally generated illustration labelled "Sample / Demo" — it is
not a screenshot of a real system, and this template does not
claim any production use.

## License

MIT — see `LICENSE`.
