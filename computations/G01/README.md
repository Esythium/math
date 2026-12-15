# G01 · When three visible factors do not determine prime pairs

Fix N = 32,348,466,150. Form two samples of eight unordered representations x + y = N from the [two lists of smaller summands](four-layer-1215/cube.json). Include both orientations. Each endpoint has one or three prime factors, all greater than 426. A visible factor is a prime at most 3,186.

**Finite claim.** Record the joint histogram of the number of prime factors and the complete visible set at the first endpoint. Also count, for each specification of at most three side-labelled visible primes, the ordered rows satisfying all its divisibility conditions. Both samples give exactly the same data, yet their prime-pair counts differ.

| Sample | (1,1) | (1,3) | (3,1) | (3,3) |
| --- | ---: | ---: | ---: | ---: |
| left | 0 | 4 | 4 | 8 |
| right | 2 | 2 | 2 | 10 |

The right sample contains 12,939,386,503 + 19,409,079,647. Specifying 461 and 467 on one side and 653 and 677 on the other distinguishes the samples.

## Verification by exhaustion

From this directory run Python 3.11 with the standard library.

~~~sh
python -I -B arithmetic-observations-v1/verify_v1.py
~~~

The function cube_check factors each endpoint by trial division, checks squarefreeness and coprimality, and enumerates every subset of the labelled visible factors of each row. Missing keys count as zero. All 29 nonzero coordinates of order at most three agree. Only two fourth-order coordinates change. Since the target differs, no function of the recorded data recovers the prime-pair count on all such samples.

This concerns selected reflection-closed samples. It gives no obstruction to existence of a prime pair among all representations of N. The additional 60 recovery tests exercise separate examples and establish no general asymptotic claim.
