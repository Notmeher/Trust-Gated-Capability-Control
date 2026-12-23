# R06 - Lemma 2 and Theorem 3

## Reviewer issue
IEEE R1-4: the Lemma 2 derivative is bounded; Theorem 3's granted-set monotonicity is not established.

## Lemma 2: the reviewer is right
With the other effective trusts fixed and positive, the derivative tends to alpha_l^(1/p) (1.3077 for uniform
weights, L = 5, p = -6), not to infinity.

| alpha_1 | T_1 | dPhi/dT_1 | alpha_1^(1/p) |
|---:|---:|---:|---:|
| 0.20 | 1e-01 | 1.3076 | 1.3077 |
| 0.20 | 1e-02 | 1.3077 | 1.3077 |
| 0.20 | 1e-03 | 1.3077 | 1.3077 |
| 0.20 | 1e-05 | 1.3077 | 1.3077 |
| 0.20 | 1e-08 | 1.3077 | 1.3077 |
| 0.40 | 1e-01 | 1.1650 | 1.1650 |
| 0.40 | 1e-02 | 1.1650 | 1.1650 |
| 0.40 | 1e-03 | 1.1650 | 1.1650 |
| 0.40 | 1e-05 | 1.1650 | 1.1650 |
| 0.40 | 1e-08 | 1.1650 | 1.1650 |

Correct statement: dPhi/dT_l = alpha_l T_l^(p-1) (sum_k alpha_k T_k^p)^(1/p-1), which is positive and tends to
alpha_l^(1/p) as T_l -> 0 with the others fixed. Sensitivity is concentrated on the weakest layer: relative to a
non-weakest layer k, the ratio of derivatives is (alpha_l/alpha_k) (T_k/T_l)^(1-p), which diverges as T_l -> 0.

## Theorem 3: monotonicity needs conditions
* Unrestricted (other trusts and weights free): in 81,840 of 200,000 random pairs the
  deeper compromise of the prerequisite gives a **higher** composite, e.g. Phi 0.009 -> 0.017.
  So the granted set need not shrink; only the bound kappa*delta does.
* Restricted (weights fixed, every other trust non-increasing): 0 violations, as
  Theorem 1's monotonicity implies (the granted set is then nested).
State in Theorem 3: the revocation condition theta_c > kappa*delta (sufficient); claim nested grant sets only under
fixed weights and non-increasing other trusts.
