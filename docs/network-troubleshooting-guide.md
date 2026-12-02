# Network Troubleshooting Guide — Starter Guide

A starter guide to working through network faults the way a
small IT team does: start at the bottom of the stack and work
up — cable and port, link and address, gateway and DNS, then
the service port, the firewall, and the application — and write
down every step so the next person starts from the log, not
from zero. This guide explains the shape of the work and the
checks to run. All examples are fictional samples for learning.
This template does not describe any real organisation, real
systems, or production use.

## Why bottom-up works

Most network faults are found at the bottom of the stack: a
loose cable, a port with no link, a device with no address.
Starting at the top — reinstalling the application, rebooting
the server — wastes time and hides the real fault. The checklist
keeps one row per step so the six kinds of failure — a fault
nobody recorded, a cable nobody checked, a link nobody tested,
a gateway nobody pinged, a service port nobody tried, and a
fault nobody escalated — are visible before they become a
bigger outage. The script in this repo,
`scripts/troubleshoot-summary.py`, is a starter example of how
to read that checklist: it prints the counts by status and by
layer, the completion percentage, the overdue steps, the steps
due within 14 and 30 days, and the high-priority steps that are
not done yet.

## The checklist shape

The script expects a CSV with these columns:

| Column | Meaning | Example (fictional) |
|--------|---------|---------------------|
| step_id | A short stable id, N01, N02, ... | N04 |
| step | The step, in plain words | Ping an outside address by IP number |
| layer | Physical, Link, Network, Transport, Application, or Documentation | Network |
| priority | High, Medium, or Low | High |
| status | Done, In progress, Not started, or Not applicable | In progress |
| owner | Who is responsible (sample names only) | Sample owner - IT support |
| due_date | When it should be done, YYYY-MM-DD | 2026-12-03 |
| note | A short human note (optional) | Sample item - IP works but names fail points to DNS |

Keep the shape fixed: same column names, same order, one row
per step, unique step ids, and only the four exact status
values and three exact priority values — the script rejects
anything else so a typo cannot silently become a "Done" step.

## The six layers

1. **Physical** — the cable, the port LEDs, and a comparison
   with a known-good device. In the sample, checking the cable
   and port LEDs (N01) is done and comparing with a known-good
   device (N13) is not started. A fault that appears on two
   devices on the same network points at the network, not at
   either device.
2. **Link** — link and address: does the device have a link,
   an IP address, and the right switch port and VLAN? In the
   sample, confirming link and address (N02) is done and
   checking the switch port and VLAN (N06) is not started. A
   wrong VLAN looks like no network at all.
3. **Network** — gateway, outside IP, DNS, and DHCP. In the
   sample, pinging the gateway (N03) is done, pinging an
   outside address by IP (N04) and testing DNS (N05) are in
   progress, and checking the DHCP scope (N07) is in progress.
   If the IP number works but the name fails, the fault is DNS,
   not the network.
4. **Transport** — the service port and the firewall rule. In
   the sample, testing the application port (N08) and checking
   the firewall rule (N09) are both not started. Ping can pass
   while the service port is closed, so a passing ping never
   proves the service is reachable.
5. **Application** — the service itself and the settings on
   the device. In the sample, restarting the service and
   retesting (N10) is done and checking the proxy or VPN
   settings (N11) is not started. Restart only after the cause
   is known — a restart before the cause is found hides the
   fault instead of fixing it.
6. **Documentation** — the record. In the sample, recording
   the symptoms and the steps tried (N12) is done and
   escalating with the log (N14) is not started. The next
   person starts from the log, not from zero, and an escalation
   with evidence gets answered faster than one with a guess.

## The four statuses

1. **Done** — the step is finished and verified, not just
   written down. Re-check it on the next review: settings
   drift and cables get moved.
2. **In progress** — started but not finished. In the sample,
   pinging an outside address by IP (N04) is in progress: the
   gateway answers, and the next test is DNS.
3. **Not started** — still to do. High-priority items in this
   state are the first work in the list, in due-date order.
4. **Not applicable** — the step does not apply to this fault.
   Use it sparingly and write why in the note column;
   "Not applicable" with no reason is a step that was skipped,
   not a step that was decided.

## Working the list

1. **Copy the sample CSV** and replace the sample rows with
   your own troubleshooting steps for your own network. Never
   put real system names, real server names, IP addresses, or
   credentials in the file.
2. **Run the script** to see where the list stands:
   `python3 scripts/troubleshoot-summary.py network-troubleshooting-guide.csv`
   Add `--as-of YYYY-MM-DD` to check the due dates from a
   different reference date.
3. **Do the high-priority open steps first.** The script lists
   them separately, in due-date order. In the sample, three
   high-priority steps are still open: pinging an outside
   address by IP (N04), testing DNS (N05), and testing the
   application port (N08).
4. **Clear the overdue list.** Any step past its due date and
   not done is a finding. Either do it, or move the date with
   a written reason — never just delete the row.
5. **Review monthly.** Networks change fast: people join and
   leave, vendors change, new faults appear. Re-run the script
   each month and add or retire rows as the steps change.

## Checks that catch real mistakes

- **Status spelling.** Only `Done`, `In progress`,
  `Not started`, and `Not applicable` are accepted. The script
  stops on anything else, so a typo like "done" or "In
  Progress" is caught instead of silently counted as nothing.
- **Step ids must be unique.** The script stops on a duplicate
  id, so two rows can never be confused for one.
- **Dates must be real dates.** The due date must be a valid
  `YYYY-MM-DD` date. The script stops on anything else, so a
  mistyped month cannot hide a deadline.
- **Two cuts must agree.** The counts by status must add up
  to the same total as the number of rows. In the sample data:
  Not started 6 + Done 5 + In progress 3 + Not applicable 0
  = 14, and there are 14 rows. If the two disagree, a row is
  miscategorised or missing.
- **Verify, do not assume.** Open the network and confirm each
  step: the cable, the link, the gateway answer, the DNS
  result, the port test. A tick in a checklist is not proof
  the fault is fixed.

## What this template does not do

- It does not change any network setting — it only tracks the
  steps. Every fix is done by hand, in your own systems, by
  someone with the right access.
- It does not store passwords, credentials, or API keys. Those
  belong in your organisation's own secure store, never in a
  repo.
- It does not prove a fault is fixed. A checklist helps the
  team follow the steps; it does not stop a bad fix that was
  applied without a real test.

## Sample / Demo notice

All steps, dates, and owners in this repo are fictional
samples for learning. The diagram in `docs/diagram.png` is a
locally generated illustration labelled "Sample / Demo" — it is
not a screenshot of a real system, and this template does not
claim any production use.
