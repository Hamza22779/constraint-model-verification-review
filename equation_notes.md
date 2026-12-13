# Mathematical provenance and checks

These numbers refer to revision 7. The review uses its own notation throughout. The standard identities and the bounds obtained from them are not presented as new mathematical theorems.

| Equation | PDF page | Origin and interpretation | Test |
|---|---|---|---|
| 1 | 23 | Existential projection onto a common set of visible decisions. Conceptual precedents include [Fichte et al.](https://doi.org/10.1016/j.artint.2022.103810) and [Zhu and Xu](https://arxiv.org/abs/2607.29431). | Collapse assignments that differ only in private bits. |
| 2 | 24 | Review notation for the two ordinary set differences of the projected sets. | Verify equality exactly when both differences are empty. |
| 3 | 25 | Logical expansion of the first difference in Equation (2). Negation applies to the entire existence test in the other model. | Compare both directions to direct set subtraction. |
| 4 | 32 | Inclusion–exclusion applied to the 75 and 66 successes across 101 common tasks in [Wu’s COVER study](https://doi.org/10.3233/FAIA260737), assessed pages 7–8. The interval is calculated in this review. | All integer overlaps from 40 through 66 yield nonnegative paired counts. |
| 5 | 43 | Counting bound derived for a finite, known decision universe. Each unresolved pair contributes zero or one. Extremes are attainable if remaining memberships can be chosen independently. | Enumerate the attainable counts for 729 partial observation patterns. |
| 6 | 57 | Standard cardinality identity for symmetric difference. Count the shared visible assignments once in the intersection. | Compare with the exact union of the two differences. |

Run `python code/equations.py` in the reviewer folder. The tests cover 4,096 ordered pairs of small models, 27 possible overlaps and 729 observation patterns. These computations check the constructed cases. They do not independently replicate the empirical studies.
