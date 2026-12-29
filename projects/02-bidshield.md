[All projects](../README.md) / 02

# BidShield · See what changed before submitting a bid

A contractor has already assembled a bid when an amendment arrives. Can the team spot a moved deadline and a newly required signature without rereading unchanged pages?

## Build the first demo

Start with [page-tagged text](../samples/README.md#bidshield). Display a timeline and clickable evidence for each change. Add local text-based PDF extraction after the comparison works. Show extraction failures prominently and keep the original documents accessible.

- **Partner A** owns page extraction, header removal and matching moved sections. Preserve raw spans before normalizing whitespace.
- **Partner B** owns version selection, side-by-side evidence and a review checklist. Show the source, old wording, new wording and manual confirmation for each item.

Support one amendment at a time. Leave scans, legal interpretation and submission automation out. An unreadable page prevents an all-clear result.

## Prove it

Flag both substantive changes, ignore reordered insurance wording and preserve the timezone. Change a single digit in a deadline and test an empty extraction. Build a labelled set of document pairs and report missed changes, false alarms and unreadable pages separately.

## Test a sale

Ask a small contractor to compare a closed public tender with its amendment. Offer a **$35 assisted review per document pair** if the evidence saves time. If customers want a compliance guarantee, decline that scope.

**Portfolio artifact** · A screen recording that jumps from a detected change to the exact supporting page, plus an error analysis for reordered text.
