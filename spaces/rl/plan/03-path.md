# The path

Read in order. A prerequisite names knowledge a writer may rely on, even when another unit intervenes. R07 can name adaptation before R09 teaches differentiation of a policy. R10 can use a two-action log-sum-exp calculation before R11 generalizes it. R08 describes search-based self-play before R19 asks when it converges.

| Unit | Title | Direct inputs | Hours | Core words |
|---|---|---|---:|---:|
| [R01](04-units/R01.md) | Learning from consequences | Arithmetic | 5 | 2200 |
| [R02](04-units/R02.md) | The value of uncertainty | R01 | 8 | 2400 |
| [R03](04-units/R03.md) | Decisions that change the future | R01, R02 | 11 | 2600 |
| [R04](04-units/R04.md) | Learning without knowing the world | R03 | 9 | 2400 |
| [R05](04-units/R05.md) | Generalization | R04 | 14 | 3100 |
| [R06](04-units/R06.md) | When learning becomes unstable | R04, R05 | 12 | 2600 |
| [R07](04-units/R07.md) | The search for useful experience | R02, R06 | 10 | 2500 |
| [R08](04-units/R08.md) | Learning to anticipate | R03, R05, R06, R07 | 13 | 3000 |
| [R09](04-units/R09.md) | Differentiating behavior | R03, R05 | 10 | 2400 |
| [R10](04-units/R10.md) | Learning from someone else’s experience | R04, R06, R09 | 13 | 3000 |
| [R11](04-units/R11.md) | The geometry of improvement | R09, R10 | 10 | 2300 |
| [R12](04-units/R12.md) | Stable policy optimization | R04, R09, R10, R11 | 15 | 3200 |
| [R13](04-units/R13.md) | Language as action | R05, R09, R12 | 10 | 2400 |
| [R14](04-units/R14.md) | Learning what is desirable | R05, R10, R11, R13 | 12 | 3000 |
| [R15](04-units/R15.md) | Reinforcement learning for reasoning | R09, R10, R12, R13, R14 | 16 | 3600 |
| [R16](04-units/R16.md) | The computational structure of thought | R08, R14, R15 | 12 | 3000 |
| [R17](04-units/R17.md) | Acting with incomplete information | R03, R07, R08, R13, R15, R16 | 16 | 3200 |
| [R18](04-units/R18.md) | Intelligence in the physical world | R08, R11, R12, R13, R17 | 18 | 3500 |
| [R19](04-units/R19.md) | When the environment learns | R03, R08, R12, R17 | 12 | 2700 |
| [R20](04-units/R20.md) | The limits of reward | R10, R11, R14, R19 | 11 | 2800 |
| [R21](04-units/R21.md) | Reinforcement learning at scale | R06, R10, R12, R15, R20 | 10 | 2500 |
| [R22](04-units/R22.md) | What can be guaranteed? | R02, R03, R06, R09, R10, R11, R12 | 16 | 3200 |
| [R23](04-units/R23.md) | What have we actually learned? | R01, R15, R16, R17, R21, R22 | 10 | 2400 |
| [R24](04-units/R24.md) | Discovering better ways to learn | R07, R08, R15, R18, R19, R20, R21, R22, R23 | 12 | 2000 |
| | **Total** | | **285** | **66,000** |

## Entry points

* **School arithmetic.** Start at R01. Use paper before Python. Teach a loop before using a simulation as evidence.
* **Known MDPs.** Attempt R01–R04 exit checks. Enter R05 after deriving a discounted backup and distinguishing truncation from termination.
* **From the AI space.** [Acting and its Ascent](../../ai/plan/05-ascents/A05-reinforcement-learning.md) share U31→R02, U32→R03, U33→R04/R06, U34→R09/R12, U35→R08 and U36→R05/R10/R13/R14/R19. Use their Bench if its tests agree. Check every missing prerequisite. R07, R10 and R11 commonly need a bridge.
* **Policy optimization to language.** Start R13 if you can derive the masked trajectory gradient, name the two laws in a sampled update, and recover a KL tilt. Repair gaps with R09–R12. For prefix search also retrieve R08.
* **Research.** Pick an [Ascent](05-ascents/README.md) after its entry units. Bring a paper to R23 and keep its held-out comparison for R24.

A skipped unit earns credit only if the reader passes its three cold tasks and can supply the smallest experiment or its exact paper equivalent. These are diagnostic gates, never a second compulsory course.
