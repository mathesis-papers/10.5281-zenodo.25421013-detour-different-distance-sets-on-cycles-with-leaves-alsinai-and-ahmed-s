# Detour different-distance sets on cycles with leaves: Alsinai and Ahmed's sunlet problem

**Authors:** Haobo Ma, Wenlin Zhang

We answer the sunlet part of Alsinai and Ahmed’s Problem 4.3 (arXiv:2611.26653v1, §4, p. 13) by showing that equal distances force entire groups of leaves and their common neighbour into the set, so both detour different-distance numbers are two. The same conclusion holds with any positive number of leaves at each cycle vertex. We classify all maximal pairs and show that replacing longest paths by shortest paths changes the family exactly when the cycle is a triangle.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25421014](https://doi.org/10.5281/zenodo.25421014)
- Concept DOI: [https://doi.org/10.5281/zenodo.25421013](https://doi.org/10.5281/zenodo.25421013)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [alsinai-ahmed-sunlet-detour](https://mathesis-omega-research.apps.chrono-ai.fun/papers/alsinai-ahmed-sunlet-detour?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Detour different-distance sets on cycles with leaves: Alsinai and Ahmed's sunlet problem. Mathesis, version 2. https://doi.org/10.5281/zenodo.25421014

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/68671084335cbb19764e2bc53e8c339d367b1366/D5/S3/Combinatorics/Graph/Sunlet/DetourPath.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/68671084335cbb19764e2bc53e8c339d367b1366/D5/S3/Combinatorics/Graph/Sunlet/DetourPath.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/68671084335cbb19764e2bc53e8c339d367b1366/D5/S3/Combinatorics/Graph/Sunlet/DetourPath.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/68671084335cbb19764e2bc53e8c339d367b1366/D5/S3/Combinatorics/Graph/Sunlet/DetourPath.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
