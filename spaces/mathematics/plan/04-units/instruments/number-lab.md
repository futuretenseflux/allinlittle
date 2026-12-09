# Instrument: Number Lab (`number-lab`)

## Purpose
Experiments with whole numbers: the reader computes, tabulates, and looks for a pattern before any theorem is stated.

## What it must do
- a modulus or prime, and a range
- an operation table (add, multiply, power) with units and zero divisors marked
- a sequence view: powers, residues, primes, continued fractions, with cycle lengths shown
- a point counter for an equation over $\mathbb{Z}/p$ or $\mathbb{F}_q$
- a $p$-adic view: digits of an integer in base $p$ and distances between integers

## Rule
Exact integer arithmetic only. Every table can be exported as text so that the reader can state a conjecture about it in words.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (19, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T01.03 | decimal expansion of a/b | shows the remainders of long division and where they first repeat; the reader compares periods for denominators 7, 13, 17 and 22. |
| T01.04 | sieve | the reader sieves to 200 and sees that removal can stop once $p\cdot p$ exceeds 200. |
| T01.04 | Euclid steps | the reader records step counts for many pairs and looks for the pairs needing the most steps (preparing the Fibonacci answer of T01.05). |
| T01.07 | multiplication table mod n | units and zero divisors colored differently; compare $n=7$ and $n=12$. |
| T01.07 | powers mod n | the cycle of $a,a^2,a^3,\dots$ and its length. |
| T01.07 | squares and two squares | the tables for P11. |
| T01.08 | decimal expansion of a/q | remainders of long division, the repeating block, and its length beside the order of 10 modulo $q$ (for P3). |
| T01.09 | roots of a polynomial modulo n | the roots of $x^2-1$ for $n$ up to 30, showing that prime moduli give at most two and composite moduli can give more. |
| T05.04 | quotient ring tables | addition and multiplication tables of $\mathbb{Z}[x]/(n,f)$ for small $n$ and $f$, with units, zero divisors, nilpotents and idempotents colored. |
| T05.05 | Gaussian primes | plots Gaussian primes in a disc and colors each rational prime by how it factors (ramified, split, inert). |
| T05.06 | finite field | $\mathbb{F}_{p^n}$ as $\mathbb{F}_p[x]/(f)$ with a log table for a generator, and the Frobenius orbits of elements displayed as cycles. |
| T10.01 | residue tables | $\left(\frac qp\right)$ against $\left(\frac pq\right)$ for P1. |
| T10.01 | continued fractions | expansions and convergents of $\sqrt d$, with $x^2-dy^2$ evaluated at each convergent. |
| T10.02 | p-adic expansions | digits, valuations, distances. |
| T10.02 | Hensel lift | roots modulo $p^k$ and their lifts, with the steps where lifting fails because $p\mid f'(a)$. |
| T10.05 | factor f mod p | factorization of a polynomial modulo primes up to 100 with degrees and multiplicities. |
| T10.06 | Frobenius statistics | factorization types of a polynomial modulo the first thousand primes, with frequencies against $/C///G/$. |
| T10.07 | prime counts | $\pi(x)$, $\psi(x)$, and counts in residue classes, with the explicit formula truncated at the first $N$ zeros drawn against $\psi$. |
| T11.08 | discrete logarithm mod p | powers of 5 modulo 23, baby-step giant-step tables, Legendre symbols. |

## Removal test
Used by 14 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
