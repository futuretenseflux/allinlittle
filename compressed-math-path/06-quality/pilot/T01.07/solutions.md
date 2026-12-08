# T01.07 Solutions, gate answers and scales

## Gate answers

1. $7\cdot 9=63=2\cdot31+1$, so the inverse of 7 modulo 31 is 9 (Euclid: $31=4\cdot7+3$, $7=2\cdot3+1$, $1=7-2\cdot 3=7-2(31-4\cdot7)=9\cdot7-2\cdot31$). The number 6 has no inverse modulo 15 because $\gcd(6,15)=3\neq1$; equivalently $6\cdot5=30\equiv0$, so 6 is a zero divisor.
2. $13$ is prime, so $2^{12}\equiv1$. Since $100=8\cdot12+4$, $2^{100}\equiv 2^4=16\equiv 3 \pmod{13}$.
3. $x=2+5t$; then $2+5t\equiv3 \pmod 7$ gives $5t\equiv1$, and $5\cdot3=15\equiv1$ gives $t\equiv 3$, so $x=17$. All solutions: $x\equiv17\pmod{35}$.
4. That the product of classes does not depend on the names chosen: if $a'=a+kn$ and $b'=b+ln$ then $a'b'=ab+(al+bk+kln)n\equiv ab \pmod n$.
5. Encryption raises $m$ to the power $e$ and decryption to the power $d$, so the result is $m^{ed}$ with $ed-1$ a multiple of $(p-1)(q-1)$. By Fermat's theorem $m^{ed}\equiv m$ modulo $p$ and modulo $q$ separately (also when $p$ or $q$ divides $m$). By the Chinese remainder theorem, agreement modulo $p$ and modulo $q$ is agreement modulo $pq$.

## Problem solutions

**P1.** Hint 1: To get the last digit of $7^{k+1}$ you only need the last digit of $7^k$; multiply it by 7 and keep the last digit. Hint 2: Once a last digit repeats, the whole sequence repeats; find the period and divide 2026 by it. Hint 3: For squares, the last digit of $n^2$ depends on the last digit of $n$ alone; square $0,1,\dots,9$.
Solution. Last digits of $7^1,\dots,7^8$: 7, 9, 3, 1, 7, 9, 3, 1. Each depends only on the one before, so the period is 4. $2026=4\cdot506+2$, so the last digit of $7^{2026}$ is the second of the cycle, 9. For squares, $n^2$ ends in the last digit of $d^2$ where $d$ is the last digit of $n$: $0,1,4,9,6,5,6,9,4,1$. So a square ends in 0, 1, 4, 5, 6 or 9 and never in 2, 3, 7, 8.
Taught: arithmetic can be done with remainders alone, which creates the need for a justification and gives impossibility proofs.

**P2.** Hint 1: $a\equiv a'$ means $a'=a+kn$ for some integer $k$; write $b'=b+ln$ too. Hint 2: Expand $a'b'$ and collect everything that has a factor $n$. Hint 3: For the prime case use Euclid's lemma: if $p\mid ab$ then $p\mid a$ or $p\mid b$.
Solution. $a'b'=(a+kn)(b+ln)=ab+n(al+bk+kln)$, so $n\mid a'b'-ab$, which says $a'b'\equiv ab$. Modulo 6, $2\cdot3=6\equiv0$ with $2,3\not\equiv0$ (also $3\cdot4=12$). If $p$ is prime and $[a][b]=[0]$ then $p\mid ab$, so $p\mid a$ or $p\mid b$ by Euclid's lemma, i.e. $[a]=[0]$ or $[b]=[0]$.
Taught: the well-definedness check of GLUE takes three lines, and a prime modulus is exactly where products of nonzero classes stay nonzero.

**P3.** Hint 1: Run Euclid on 101 and 17: $101=5\cdot17+16$. Hint 2: Continue, $17=1\cdot16+1$, and write 1 as a combination of 17 and 101. Hint 3: For $6x\equiv4 \pmod{10}$ divide the whole statement "$10\mid6x-4$" by 2.
Solution. $1=17-16=17-(101-5\cdot17)=6\cdot17-101$, so $17^{-1}\equiv6$ and $x\equiv6\cdot5=30$; check $17\cdot30=510=5\cdot101+5$. For $6x\equiv4\pmod{10}$: $g=\gcd(6,10)=2$ divides 4, so it reduces to $3x\equiv2\pmod5$, solved by $x\equiv 3^{-1}\cdot2=2\cdot2=4\pmod5$; the classes modulo 10 that are 4 modulo 5 are 4 and 9. Two solutions because $g=2$.
Taught: Bezout becomes a procedure, and the number of solutions of a linear congruence is $\gcd(a,n)$ or none.

**P4.** Hint 1: If $ax\equiv ay$ and $p\nmid a$, cancel $a$ (no zero divisors modulo $p$); so the map is injective. Hint 2: An injective map of a finite set to itself is surjective, so it is a shuffle. Hint 3: The product of all the shuffled classes is both $\prod x$ and $a^{p-1}\prod x$; cancel the product, which is nonzero.
Solution. Multiplication by $a$ sends nonzero classes to nonzero classes (no zero divisors) and is injective by cancellation, hence bijective on the $p-1$ nonzero classes. Let $P=1\cdot2\cdots(p-1)$. Then $P\equiv\prod_x (ax)=a^{p-1}P$. $P$ is a product of nonzero classes, so nonzero, so cancellable: $a^{p-1}\equiv1$.
Taught: a unit shuffles the units, and comparing two products of the same set is the proof of Fermat (and, one level up, of Lagrange).

**P5.** Hint 1: $x$ is its own inverse when $x^2\equiv1$; find all such $x$ modulo a prime. Hint 2: $(x-1)(x+1)\equiv0$ forces $x\equiv\pm1$. Hint 3: The other $p-3$ classes split into pairs $\{x,x^{-1}\}$, each with product 1.
Solution. Self-inverse classes: $x^2\equiv1\iff p\mid(x-1)(x+1)\iff x\equiv\pm1$; these are distinct for odd $p$. The remaining $p-3$ nonzero classes pair off with their inverses, each pair contributing 1. So $(p-1)!\equiv1\cdot(p-1)\cdot1\equiv-1$. Check $p=7$: pairs $(2,4)$, $(3,5)$, and $1\cdot6\equiv-1$.
Taught: pairing a finite set with an involution reduces a product to the fixed points.

**P6.** Hint 1: $2^{14}=16384=15\cdot1092+4$. Hint 2: $2^{10}=1024=3\cdot341+1$, so $2^{340}=(2^{10})^{34}$. Hint 3: For 561, compute powers with the instrument or repeated squaring, and note which bases share a factor with 561.
Solution. $2^{14}\equiv4\not\equiv1$ modulo 15, which exposes 15 as composite. $2^{340}\equiv1 \pmod{341}$ although $341=11\cdot31$ is composite. Modulo 561: $2^{560},5^{560},7^{560},13^{560}\equiv1$, while $3^{560}\equiv375$ and $11^{560}\equiv154$ (the bases 3 and 11 share a factor with 561). So the test can be fooled by a composite, and 561 fools it for every base coprime to it (proved in section 5).
Taught: the converse of Fermat fails, so $a^{n-1}\equiv1$ cannot certify primality.

**P7.** Hint 1: If $\Phi(a)=\Phi(b)$ then $m$ and $n$ both divide $a-b$; use $1=mx+ny$ to show $mn$ divides it. Hint 2: Both sets have $mn$ elements. Hint 3: For the numbers: solve $x\equiv2\ (3)$, $x\equiv3\ (5)$ first, then combine with $x\equiv2\ (7)$.
Solution. Proof as in the text: $a-b=mk$, $n\mid mk$, $k=mkx+nky$ so $n\mid k$, so $mn\mid a-b$; injective, equal sizes, so bijective. Numbers: $x=3+5t$, $3+5t\equiv2 \pmod 3$ gives $2t\equiv2$, $t\equiv1$, $x\equiv8\pmod{15}$. Then $x=8+15s$ with $8+15s\equiv2\pmod7$ gives $1+s\equiv2$, $s\equiv1$, $x=23$. Check: $23=7\cdot3+2=4\cdot5+3=3\cdot7+2$, so the remainders modulo 3, 5, 7 are 2, 3, 2.
Taught: a number modulo $mn$ is the same as an independent pair of numbers, and Bezout tells you how to reassemble.

**P8.** Hint 1: $x^2\equiv1\pmod{105}$ iff it holds modulo 3, 5 and 7. Hint 2: Modulo a prime, $(x-1)(x+1)\equiv0$ forces $x\equiv\pm1$. Hint 3: Choose a sign for each prime and reassemble with the Chinese remainder theorem.
Solution. Each prime gives two solutions, so $2^3=8$ in all, one for each sign pattern. Writing the signs modulo $(3,5,7)$: $(+,+,+)\to1$, $(+,+,-)\to76$, $(+,-,+)\to64$, $(-,+,+)\to71$, $(+,-,-)\to34$, $(-,+,-)\to41$, $(-,-,+)\to29$, $(-,-,-)\to104$. The list is $1,29,34,41,64,71,76,104$, and they pair as $x$ and $105-x$.
Taught: solution counts multiply across coprime moduli because a solution modulo $mn$ is a pair of solutions.

**P9.** Hint 1: Write 1000 in binary, $1111101000$, and square-and-multiply, reducing modulo 101 each time. Hint 2: For RSA compute $\varphi=60\cdot52$ and find $d$ with $17d\equiv1 \pmod{3120}$ by Euclid. Hint 3: Encrypt with repeated squaring; to check the decryption, test it modulo 61 and modulo 53 separately.
Solution. Chain for $3^{1000}$ modulo 101: $3^{31}\equiv18$; $3^{62}\equiv21$; $3^{125}\equiv10$; $3^{250}\equiv100$; $3^{500}\equiv1$; $3^{1000}\equiv1$. Nine squarings and five multiplications by 3: 14 multiplications. (Check by Fermat: $3^{100}\equiv1$.) RSA: $n=3233$, $\varphi=3120$. Euclid: $3120=183\cdot17+9$, $17=9+8$, $9=8+1$, so $1=2\cdot9-17=2\cdot3120-367\cdot17$, hence $d\equiv-367\equiv2753$. With $m=65$: $65^2\equiv992$, $65^4\equiv1232$, $65^8\equiv1547$, $65^{16}\equiv789$, $65^{17}\equiv789\cdot65\equiv2790$. Decrypt: $2790\equiv45 \pmod{61}$ and $\equiv34\pmod{53}$; $d\equiv53\pmod{60}$ and $\equiv49\pmod{52}$, so $45^{53}\equiv4\equiv65\pmod{61}$ and $34^{49}\equiv12\equiv65\pmod{53}$; by the Chinese remainder theorem $2790^{2753}\equiv65\pmod{3233}$.
Taught: modular powers cost about $2\log_2e$ multiplications, and decryption works because Fermat holds at each prime separately.

**P10.** Hint 1: List the squares modulo 4. Hint 2: Modulo 3 the squares are 0 and 1; when can $x^2+y^2\equiv0$? Hint 3: After $x=3a$, $y=3b$, $z=3c$ the equation is the same with smaller numbers; use a least counterexample.
Solution. Squares modulo 4 are 0 or 1; sums of two are 0, 1, 2; so $4k+3$ is never a sum of two squares. For $x^2+y^2=3z^2$: modulo 3 the left side must be 0, which needs $3\mid x$ and $3\mid y$ ($1+0,1+1\not\equiv0$). Then $z^2=3(a^2+b^2)$ gives $3\mid z$ and $a^2+b^2=3c^2$ with $|c|<|z|$ if $z\neq0$. A solution with least $|z|>0$ would produce a smaller one: contradiction; so $z=0$ and $x=y=0$.
Taught: reduction modulo a well-chosen number proves impossibility, and combined with descent it proves it for every size.

**P11.** Hint 1: Run the preset for all primes below 100 and compare the three yes/no columns. Hint 2: Sort by $p$ modulo 4, then by $p$ modulo 8. Hint 3: Look for which two columns are identical.
Solution. $-1$ is a square modulo $p$ iff $p\in\{2,5,13,17,29,37,41,53,61,73,89,97\}$, the same set as the primes that are sums of two squares ($p=2$ or $p\equiv1\pmod 4$). $2$ is a square modulo an odd $p<100$ iff $p\in\{7,17,23,31,41,47,71,73,79,89,97\}$, i.e. $p\equiv\pm1\pmod 8$. Belief: the primes that are sums of two squares are 2 and those $\equiv1\pmod4$.
Taught: experiment on the finite fields finds the two-squares pattern and shows that squareness depends on $p$ modulo a fixed number.

## Scales

Skills: inverses, powers and linear congruences modulo $n\le30$. Generator: choose $n$ at random from 7 to 30 and one of four item types with equal probability. (a) Inverse: pick $a$ in $2,\dots,n-1$, coprime to $n$ in two cases out of three; ask for $a^{-1}$ or "no inverse, and why". (b) Power: pick a unit $a$ and an exponent between 40 and 300; the answer comes from the order of $a$. (c) Linear congruence $ax\equiv b$: pick $g=\gcd(a,n)$ equal to 1 half the time and larger otherwise, and $b$ a multiple of $g$ in three cases out of four; ask for all solutions or for their number. (d) Mixed: decide if an inverse exists and use it to solve. A reader passes the gate with ten mixed items in fifteen minutes without error, and then stops.

Ten sample items with answers:
1. Inverse of 8 modulo 21. Answer 8 ($64=63+1$).
2. Inverse of 11 modulo 30. Answer 11 ($121=120+1$).
3. Inverse of 5 modulo 24. Answer 5.
4. Inverse of 6 modulo 25. Answer 21 ($126=125+1$).
5. Last digit of $7^{123}$. Answer 3 (order 4; $123\equiv3$; $7^3=343$).
6. $2^{50}$ modulo 29. Answer 5 ($\varphi=28$; $2^{50}\equiv2^{22}$).
7. $13^{100}$ modulo 19. Answer 6 ($100\equiv10\pmod{18}$).
8. Solve $9x\equiv6 \pmod{15}$. $g=3$ divides 6; answer $x\equiv4,9,14$.
9. Solve $4x\equiv10 \pmod{26}$. $g=2$ divides 10; answer $x\equiv9,22$.
10. Solve $6x\equiv9 \pmod{21}$. $g=3$ divides 9; answer $x\equiv5,12,19$.
