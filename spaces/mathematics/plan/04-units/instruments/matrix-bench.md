# Instrument: Matrix Bench (`matrix-bench`)

## Purpose
Matrix algorithms one step at a time, with the numbers visible.

## What it must do
- enter a matrix over $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{F}_p$
- elimination step by step; $LU$, $QR$, eigen and singular decompositions
- perturb an entry and watch the answer move: conditioning
- iterative methods with the residual plotted

## Rule
Exact arithmetic over $\mathbb{Q}$ and $\mathbb{F}_p$; floating point is switched on deliberately and labeled.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (17, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T03.01 | step-by-step elimination | the reader chooses each row operation and sees the matrix, the elementary matrix used, and the accumulated $L$; switch the field between $\mathbb{Q}$ and $\mathbb{F}_p$. |
| T03.01 | lights out over F2 | the board, its matrix, and the reduced form, for P11. |
| T03.02 | kernel and image | reduce a matrix and highlight pivot columns (a basis of the image) and the free-variable vectors (a basis of the kernel). |
| T03.05 | eigen-finder | drag a vector and watch when $Av$ becomes parallel to $v$; report $\chi_A$ and the eigenspaces. |
| T03.06 | Gram-Schmidt | step through the orthogonalization of three vectors in $\mathbb{R}^3$, showing each projection removed and the growing columns of $Q$ and $R$. |
| T03.07 | condition number | perturb $b$ and watch the relative change of $x$ against the bound $\kappa\,\/\delta b\//\/b\/$. |
| T05.07 | Smith normal form over Z and k[x] | the reader performs P5 step by step and watches the gcds of minors stay fixed. |
| T05.12 | Kronecker product | the reader forms $A\otimes B$ for $2\times2$ matrices and checks the trace and determinant identities of P5. |
| T07.09 | Smith normal form over Z | row and column operations on $\partial_2$ of the Klein bottle. |
| T07.10 | Smith normal form over Z | cellular boundary matrices of P8. |
| T08.04 | exponential of sl2 | choose $X$ and see $e^{tX}$ trace a one-parameter subgroup; find the region of $SL_2(\mathbb{R})$ not reached. |
| T09.03 | discretized Green's operator | eigenvalues of $G$ on a grid against $1/(k^2\pi^2)$. |
| T09.11 | iteration | Jacobi, Gauss-Seidel, SOR and CG on the model problem, log error against step. |
| T09.11 | QR algorithm | watch subdiagonal entries of $A_k$ shrink at rates $/\lambda_{i+1}/\lambda_i/$. |
| T11.02 | Laplacian cofactor | delete a row and column of a Laplacian and take the determinant, for P1 and P4. |
| T11.05 | graph spectra | adjacency and Laplacian eigenvalues for P1 to P3. |
| T11.07 | quantum circuit | apply Hadamard, CNOT and oracle matrices to state vectors; watch Grover's state rotate in the plane of the marked and uniform states. |

## Removal test
Used by 15 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
