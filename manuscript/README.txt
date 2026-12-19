Detour different-distance sets on cycles with leaves: Alsinai and Ahmed's sunlet problem
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 in this directory.
Alternatively, run pdflatex note.tex twice. The bibliography is inline.

The proof in the note treats every cycle length n >= 3 and any positive
number of leaves at each index. The linked Lean declarations cover the
longest path formula between different indices for n >= 3 and the two
detour extrema for n >= 4, both with one leaf per index.

Run python3 verify.py with Python 3.9 or later and assertions enabled.
Only the standard library is needed. Each line gives the leaf counts
in cyclic order, the number of nonempty proper subsets per metric,
the number of maximal geodesic pairs and the number of maximal detour
pairs. The script enumerates all simple paths from each vertex and
tests all subsets in that range, comparing qualifying sets by inclusion.
It checks Theorem 1 for all assignments of one or two leaves per index
when 3 <= n <= 6 and for one per index when 7 <= n <= 9.

SHA-256 of the UTF-8 output with LF line endings
100f3f0623eba07d0e4e1690c6bfbdb1dc267ff9f06c44546d7304fac4fbdcfe
