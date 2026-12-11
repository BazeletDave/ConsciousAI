# Controlled evidence publication

Collection artifacts are review inputs, not approved research findings. Publication is restricted to existing authorized repository paths and requires a reviewed pull request. No collector receives repository write authority.

## Release procedure

1. Select a successful canonical main workflow run and its artifact ID. Record run ID, source commit, artifact digest and expiry.
2. Download original archive bytes and compare SHA256 with the provider digest. Reject mismatches, duplicate archive paths, unexpected paths, symlinks, oversized entries and invalid JSON.
3. Compare every proposed file against current main, not merely the collection-time baseline. Preserve human review flags, rights restrictions, record identities and historical continuity. Reject stale or conflicting changes.
4. For learning ledger snapshots, recompute event hashes using the existing producer serialization, verify adjacent references, anchor and overlapping historical events, and verify snapshot digest. Do not infer complete archived history from a retained window.
5. Stage only explicitly authorized files on a review branch. Record exact source and proposed file hashes, validation results, limitations and reviewer authorization. Do not publish restricted evidence or private audit findings.
6. Require human approval of the exact proposed commit and successful applicable CI before merging. Revalidate if main or the proposed commit changes. Retain source archives in an authorized durable evidence store before temporary artifact expiry.
7. Verify deployed feed versions and freshness after publication. Escalate failures without bypassing controls.

## Scope and limitations

This procedure does not authorize candidate publication, automatic model promotion, or independent assurance claims. Repository workflow monitoring is detective rather than native branch protection. External independent reviewers must reproduce checks and document their own conclusions. Until durable storage, review and deployment verification are established, publication remains conditional.
