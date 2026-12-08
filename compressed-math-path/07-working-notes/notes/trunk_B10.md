# Batch B10 report: T06.06, T06.07, T06.08, T06.09

Specs written in `04-units/trunk/`: T06.06-fourier-series.md, T06.07-the-fourier-transform-and-distributions.md, T06.08-differentiation-and-the-fine-structure-of-functions.md, T06.09-limit-laws-the-central-limit-theorem.md. All validate with 0 errors and 0 warnings. Word counts (body): 1724, 1671, 1642, 1780. Two are slightly above the 1,700 target (below the 1,900 warning line). The content of T06.06 and T06.09 is unusually wide, and cutting further would mean dropping kernels or problems.

## (a) Map items in my areas, on my units' topics, not claimed

ANA
- ANA-C-192 (divergence of Fourier series of a continuous function, L2): claimed by T09.01 (Banach-Steinhaus). T06.06 gives only the Lebesgue-constant estimate (P4).
- ANA-C-209/210: 209 is claimed in T06.08 as an L1 mention. 210 (Hilbert transform, L1) is claimed in T06.06 only as the conjugate function behind $L^p$ convergence of Fourier series.
- ANA-C-218 to ANA-C-223 (Sobolev spaces, embeddings, traces, Weyl lemma, Lax-Milgram): these belong to T09.07.
- ANA-C-133 (Lusin and density of $C_c$ for Radon measures, L2): there was no room in T06.08, and it is not needed there.
- ANA-C-116 (FTC for the Riemann integral): belongs to T04.06.
- ANA-C-017 (Cantor set and function), ANA-C-086/087 (convolution, approximate identities): these belong to T06.01 and T06.04. My units use them but do not teach them.

PRB
- PRB-C-053 (convergence of moments via UI): uniform integrability arrives in T06.10, after T06.09. It could be added to T06.10 as a remark.
- PRB-C-081 (delta method): belongs to T06.13 (in its skeleton content).
- PRB-C-177 (total variation and Wasserstein distances, L1): there was no room. It fits T06.11 (coupling) better.
- PRB-C-175 (relative entropy variational formula, L1), PRB-C-170/171/173 (Varadhan, Gartner-Ellis, Schilder): these are ladder material. T06.09 teaches Cramér at L2 and Sanov at L1 only.
- PRB-C-174, PRB-P-029 (Hoeffding, Bernstein, McDiarmid): T06.10 has Azuma-Hoeffding.
- PRB-C-010 (MGFs and PGFs): an earlier unit or T06.10 (generating functions). T06.09 uses MGFs only inside Chernoff.
- PRB-T-034 (Skorokhod a.s. arguments, L1): only implicit, via Skorokhod on $\mathbb{R}$ (PRB-C-067 is claimed).
- PRB-C-082 (Stein's method, L1): there was no room. Lindeberg replacement is the L2 representative.

Outside my areas (claimed only where taught fully): CMB-C-018 (Stirling) is claimed in T06.09. Not claimed but taught: TCS-C-120 / TCS-C-122 (entropy and source coding at L3; T06.09 reaches L2 for source coding and does not cover mutual information); APM-C-106 (sampling theorem, uncertainty: taught in T06.07); PDE-C-048, PDE-C-074, PDE-C-083, PDE-P-006 (heat kernel, transform solutions, fundamental solutions: T06.07 teaches them at the level of a first look); DYN-P-025 (equidistribution: T06.06). The owners of those areas may want to point at these units.

## (b) Skeleton concerns

1. **T06.09 is overloaded for 14 hours.** It holds weak convergence, Prokhorov, characteristic functions, two CLT proofs, the Poisson limit, the multivariate normal, LLT and Stirling, Cramér, and entropy with source coding. At qualifying-exam level the CLT core alone (portmanteau, Helly/tightness, cf, Lévy, Lindeberg-Feller) is about 12 hours. Proposed fix: move entropy and source coding (beat 10) to T11.08, which already treats them at L2, and raise T06.09 to 16 hours. Alternatively split it into "Weak convergence and the CLT" and "Large deviations and entropy".
2. **Lindeberg-Feller is taught at L3 (sufficiency, via characteristic functions).** The skeleton marks only "Lindeberg's replacement argument (L2)". Map item PRB-C-077 is L3 and is a qualifying-exam staple, so I read the skeleton's L2 as applying to the replacement *proof*. Feller's converse is L1.
3. **Extra moves used, beyond the skeleton's lists.** I added DENSIFY to T06.08: Lebesgue differentiation is the textbook DENSIFY. I added BOUND to T06.07: Heisenberg. Both moves are introduced in Book 4. If the skeleton's moves lists are meant to be exhaustive, add them there.
4. **T06.08 hours (12) are tight.** It carries the maximal function, differentiation, BV/AC, Lebesgue-Stieltjes, Riesz-Markov, change of variables and Hausdorff dimension. Riesz-Markov and Hausdorff are at L2. Suggest 14 hours, or move Hausdorff dimension to T09.10 (dynamics), where it is used.
5. **T06.06 hours (14) are realistic**, but only because divergence is deferred to T09.01, as the skeleton intends.
6. **Requires lists.** T06.08's requires lists only T06.05, but my spec uses Fourier kernels (T06.06) and distributions (T06.07) in problems P5 and beat 7. This is allowed by path order, but the skeleton could list T06.07 to make the dependency explicit. T06.09 uses the T06.08 material (cdfs, dual of $C(K)$); T06.08 should be added to T06.09's requires.
7. **Pontryagin duality.** The skeleton places it at L2 in T06.07, but topological groups first appear in T07.07. The spec restricts it to the four concrete groups ($\mathbb{Z}/n$, $\mathbb{Z}$, $\mathbb{R}/\mathbb{Z}$, $\mathbb{R}$).

## (c) Mathematical points to double-check

- **Characteristic-function convention.** I use $\varphi_X(t)=\mathbb E e^{itX}$ (the universal probability convention), with $\varphi_X(t)=\hat\mu_X(-t/2\pi)$ in the conventions' notation. Conventions section 3 does not mention characteristic functions. The orchestrator may want to add this line to conventions.md.
- **Heat equation normalization.** I use $u_t=u_{xx}$ (kernel $(4\pi t)^{-1/2}e^{-x^2/4t}$, ring modes $e^{-4\pi^2n^2t}$). T06.12 will use the generator $\frac12\Delta$, so builders should flag the factor.
- **Poisson summation in T06.07 P7** is applied to $1/(x^2+a^2)$, which is not Schwartz. The builder note states a sufficient hypothesis: $f,\hat f$ continuous and $O((1+|x|)^{-1-\delta})$.
- **T06.09 P7:** for $-1\le a<-\frac12$ the limit of $S_n/s_n$ is non-normal but unbounded. The problem deliberately asks only for $a\ge-\frac12$ (CLT) and $a<-1$ (bounded limit).
- **Gibbs constant** ($\frac2\pi\operatorname{Si}(\pi)\approx1.179$ for a jump of 2), the Lebesgue-constant lower bound $\frac4{\pi^2}\sum_{k\le N}1/k$, the $\zeta(4)$ computation via $B_2$, the transforms $e^{-|x|}\mapsto2/(1+4\pi^2\xi^2)$ and $1/(1+x^2)\mapsto\pi e^{-2\pi|\xi|}$, and $\mathcal F[\operatorname{p.v.}1/x]=-\pi i\operatorname{sgn}\xi$ were all checked by hand. They are [from memory] in the sense that no external source was fetched.
- **Weak-type constant.** The weak (1,1) constant $3^n$ is the one obtained with the centered maximal function and the Vitali lemma in its factor-3 form.
