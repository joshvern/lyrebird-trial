# Amendment: review reruns, peer checklist, document availability and editions

Adopted 2026-12-15, owner decision 183. Recorded in the trial ledger before this
publication, and published before ticket 3's repeated review and before any
later peer starts. It has four parts with different starting tickets. Part 1
was written after ticket 3's second review was rejected; that rejection is its
reason, and without part 1 ticket 3 would end as NOT ATTEMPTED. Parts 3 and 4
were written after tickets 1 and 2 were graded. The draw, commitments, grading
code, author inputs, author time, hand-in limits and earlier results do not
change. All 21 positions remain in the results table.

## 1. A review our harness prevented is repeated once (from ticket 3)

Ticket 3 has two recorded review rejections. The first (ledger entry 112)
found content errors, and the peer used the ticket's one substantive
correction. The second (entry 123) passed every content check in both cases:
pin directions, extraction, plan, vectors, public inputs and visibility. On the
documents check, titles, editions, dates and cited pages matched, but the check
failed for two reasons that came from our harness. The reviewer could not
verify file digests: our harness denies shell commands, and we launched the
reviewer with the prompt that asks it to run `sha256sum`, not the variant used
for tickets 2 and 4, which supplies digests computed by the custodian. And the
first document, a 396-page scan larger than the reviewer's file limit, was
shown as a pointer to page-range copies that we made. Two earlier review jobs
for ticket 3 stopped in our harness before producing any review; they are not
counted as reviews.

Rule from ticket 3 on: when a review fails only on a check that the reviewer
could not perform because of our harness (a command we deny, or a file layout
we changed), and every other check passes in both cases, the custodian verifies
the affected property mechanically and records the method and result in the
ledger. The review is then repeated once, in a new reviewer conversation, with
the harness fixed and the same sealed peer work, unchanged. The rejected review
stays in the ledger. Content failures keep the existing limits, including the
published public-text exception. A rejection of the repeated review ends the
ticket as NOT ATTEMPTED.

For ticket 3 the custodian matched both fetched originals and the second
review copy to their recorded SHA-256 digests. For the first document, it
compared rounded page dimensions, extracted text and raw image-stream digests
across all 396 pages in the 20 copies, with no difference. The recorded
control found 396 distinct page signatures and rejected a shifted-page
comparison. The
repeated review receives the custodian's digests and a description of the
page-range layout, and states that it relied on them.

Ticket 4 is not covered: its second rejection (entry 154) failed content checks
(extraction, plan and visibility) while its documents check passed. It will be
recorded as NOT ATTEMPTED under the existing rule when the serial order allows.

## 2. The peer sees the reviewer's checklist (from ticket 7)

This part responds to observed reviews: three of the four reviews under the
visible-checks checklist rejected peer content on extraction, plan or
visibility (entries 112, 145 and 154). From ticket 7 the peer, who writes each
ticket's hidden cases, receives `REVIEW-CHECKLIST.md`, rendered by the same
code from the same template, timing section and opaque ticket id as the
reviewer's copy, so the two copies are byte-identical. One added assignment
line asks the peer to check every item for both cases before finishing, says
the reviewer applies the checklist independently, and restates the published
correction limits. The peer's self-check also reports an unused extraction
source as a violation; the sealed plan validator already rejects that at
compilation, so the peer now sees it earlier. The reviewer, the checklist
itself and every rejection gate are unchanged.

Tickets 5 and 6 end as NOT ATTEMPTED before any peer starts (part 3 below and
the dcf77 cap pre-registered at the draw), so ticket 7 (t55xx) is the first
under this part. Tickets 7 and 8 were staged before adoption, and no peer had
started on either: their output folders hold only the issued self-check, and no
peer launch is recorded for them. For them the custodian adds the checklist once, replaces the
unread copy of the self-check with the new version, and records both in the
ledger with SHA-256 digests. Their peers get a one-line launch note pointing to
the checklist, because their issued assignment text stays as issued. Later
tickets receive the checklist at staging and the revised self-check when
documents are installed. The tool changes were tested on synthetic
data before adoption. Final summaries will report tickets 3 to 6 and 7 to 21
separately for this part.

SHA-256 digests of the changed tools follow. The new shared renderer has no
prior digest. They identify exact local bytes; they do not independently
certify adoption time.

| File | Before SHA-256 | After SHA-256 |
|---|---|---|
| `custodian.py` | `f98ec782956b2ba1a85b81a0d2375a4aebf3c4a1e0a8f6c4c9424f7b08b92935` | `ee901f22f81ce92f96c87e1176c39183b097c7372636b8aba54dc256884c1306` |
| `peer_selfcheck.py` | `3c16b946d738b815d531cc471f8f3c3e853e730c1c3f348b2977d02653e6c8bf` | `eee17183e9ce54cbd4ccbd6229b52254f2f2f912160a7af36c14533fc26edac5` |
| `review_checklist.py` | `ABSENT` | `919277d3ad7eace1e74dcaa6e9576d05da1675537016d463b590b05337071b03` |
| `stage_peer.py` | `5fe19756f2565d737ac7fad20ec55957901cf770eea0074e58c32ef7f0a3fdb2` | `25fea0a119ffbd22920ae37ab28f179a7dc77d9b12d3eb0d44e0d80703ffd060` |

## 3. Tickets whose named documents are sold or behind a login (declared before their turn)

Trial rule 14 stops a ticket before its peer starts when a named document is
not public (NOT ATTEMPTED, no substitute document). For the five tickets below,
the publisher sells the named document or limits it to registered customers.
We declare now, before their turns, that each will be recorded as NOT
ATTEMPTED for this reason, without a further search, so the outcome cannot
depend on anything seen later. We count as available only the publisher's own
file, a standards body's free programme, or an archived capture of the
publisher's own free download; we do not use uploads or copies without shown
permission, and we do not buy documents. These findings describe the
publisher's access terms; they do not prove that no other lawful copy exists.

| Ticket | Document named on the card | Publisher's access terms found |
|---|---|---|
| 5 xy2-100 | SCANLAB XY2-100 Interface Specification | Customer-portal login; public pages carry connector pin-outs only. The title also fits two interface variants. |
| 9 cjtag | IEEE Std 1149.7-2009 | Sold by IEEE. |
| 11 ieee488 | IEEE Std 488.1-2003 | Sold by IEEE. |
| 16 sae_j1850_vpw | SAE J1850 Class B Data Communication Network Interface | Sold by SAE, in several editions; the title names none. A copy filed as an exhibit in a public patent-office case was found; its authorization is not established, so it is not used. |
| 17 cec | HDMI Specification 1.4b Supplement 1 CEC | Licensed HDMI adopters only, by login. |

Evidence: one automated web search covered the documents of tickets 7 to 21;
a second, run by a different AI system, searched again for the unresolved
titles after reading the first report, so the two are not independent. Ticket
5 had its own fetch attempt and two further web searches. Search queries
contained document names, editions, publishers and source or access terms,
nothing about this project. The dated
reports will be published with the final results.

Two more tickets have documents we have not found: flexray (the FlexRay
Consortium's specifications 3.0.1; the consortium's site is gone and the
specifications moved to ISO) and usb_power_delivery (Revision 2.0 Version 1.3;
the publisher lists it historically and serves newer revisions, and we did not
check the contents of its download bundles). They are not declared here: the
custodian's fetch at their turn decides under rule 14. The documents for aud
(whether the publisher requires a login) and pjdl (its versioned "PJDL
Specification v5.0") are also settled at their turn.

With ticket 6's cap, six of the 21 tickets are now planned to end as NOT
ATTEMPTED before any peer starts. Ticket 1's hand-in passed both cases, but its
final status is NOT ATTEMPTED because an isolation audit failed due to a defect
in our own scan. Ticket 4 will be NOT ATTEMPTED after two review rejections.
So eight of the 21 positions are or will be NOT ATTEMPTED. Ticket 2 is FAIL. All stay in the denominator.

## 4. What counts as an edition ambiguity (from ticket 7)

Some cards name a document by title without a revision. We now read rule 14
this way. The custodian fetches the document from the publisher's own URL for
that title at fetch time and records the URL, fetch time and SHA-256; that
file, with the revision and date printed in it, is the ticket's document. An
unversioned web page is its content at fetch time, recorded by SHA-256. An
edition ambiguity exists, and stops the ticket, when the title fits documents
with different timing rules for the drawn protocol and the publisher does not
serve one current file under that title that settles it.

This reading lets some titles proceed that could otherwise have been treated
as ambiguous. We applied it before adoption, when fetching the documents for
tickets 7 and 8, after tickets 1 and 2 were graded and before either ticket's
peer started. It is adopted now. Ticket 7 uses the Microchip ATA5577C datasheet
DS70005357B; ticket 8 uses Vishay document 80071 Rev. 2.3 (26 June 2024) and
the SB-Projects page as fetched on 2026-12-15. It also governs pjdl's unversioned "PJON Protocol
Specification" at its turn.
