# Fe Builders Challenge 2026: what predicted success

Fe0 entered the [Fe Builders Challenge 2026](https://fe-lang.org/contest/) and did not make the
shortlist. This report reads the other 79 entries to find what the shortlisted ones had.

Sources:
- the [archive](https://github.com/fe-lang/fe-builders-challenge/tree/main/2026) of all 80
  submissions at their judged commits;
- the [results post](https://blog.fe-lang.org/posts/fe-builders-challenge-winners/) and the
  contest rubric.

78 repositories were cloned; FeRecords was deleted and Gavel could not be fetched.
[`metrics.py`](metrics.py) computed [`metrics.csv`](metrics.csv). On top of the metrics, we read
the READMEs and core Fe files of three groups: the 3 winners, the other 10 shortlisted projects,
and 12 strong projects that were not shortlisted, as a control group.

## How the judging worked

- The 80 entries were split into 4 groups of about 20.
- In each group, two judges independently picked their top two, which gave 13 shortlisted.
- The jury then ranked the 13 on the rubric: 30% technical quality, 25% Fe-specific value,
  20% originality, 15% usefulness, 10% docs and demo.

So the first filter is to be one judge's favourite out of 20, and the first screen of the
README carries most of the weight.

Most of the jury works on Ethereum: the Geth testing and fuzzing developer, an EVM security
researcher, the BuidlGuidl founder, and the EF dev-tooling lead. Two jurors are Fe core
developers.

## Numbers

The shortlist rate across all 78 cloned entries is 13/78 = 17%.

| Signal | Shortlisted | Rest | Shortlist rate with signal |
|---|---|---|---|
| Browser (WebAssembly) target | 6/13 | 7/65 | 46% |
| Video | 7/13 | 9/65 | 44% |
| Live demo | 7/13 | 10/65 | 41% |
| More than 10k lines of Fe | 8/13 | 9/65 | 47% |
| Gas compared with Solidity | 6/13 | 30/65 | 17% |

The median entry has 14.3k lines of Fe on the shortlist and 2.5k on the rest. The line counts
include generated fixtures: VeriFe's 241k lines are about 95% fixtures, and it was not
shortlisted. The sample is small and the groups were random, so the table shows correlations,
not causes.

## What predicted success

### Topic

1. **A problem that Ethereum practitioners already feel, named on line 1.** Examples:
   - sandwich attacks (AnyOrder);
   - reentrancy (Typed CEI);
   - reading past storage (Ferrotype);
   - validating mainnet blocks (fevm-replay);
   - a false answer disputed on chain (Tensile).
2. **Something new, not a port.** Ports of existing verifiers and math libraries all missed,
   however rigorous: fe-zk, fe-groth16, Ultrahonk-fe, fe-fixedpoint, Fathom, SplitChai. At gas
   parity with Solidity, a port answers "why not Solidity?" badly.
3. **Testing and checking tools did well.** exhaust, FeCheck, Sparktest and Fe Compatibility
   made the shortlist, before a jury that includes a fuzzing specialist.
4. **Crowded niches split the vote.** VeriFe and Dimension had excellent evidence. They most
   likely lost to Assay, Ferrotype or Typed CEI in their group.

### Fe-specific value

5. **A claim that only Fe makes possible, shown as a compiler error.** The claim is stated,
   for example "Remove Fe and nothing is left" (exhaust). Pacioli and Typed CEI then paste the
   exact diagnostic that enforces it.
6. **A Fe feature put to work it was not obviously meant for.** exhaust runs a model checker
   in `const fn`. Tensile puts layer shapes and fixed-point scales in const generics. By
   contrast, "`uses` shows which handler moves money" had become boilerplate: many entries
   that missed the shortlist said it too.
7. **One effect-free core on EVM, native and WebAssembly, with a browser page that runs it.**
   Tensile, fevm-replay, Assay, Ferrotype, Fe Codec and Sparktest all do this.

### Evidence and completeness

8. **Differential tests against an independent reference, with exact counts, and proof that
   the check can fail.** Examples:
   - NumPy: "10,000 images, 0 mismatches" (Tensile);
   - geth and ethereumjs (fevm-replay);
   - `@ethereumjs/trie` vectors (Ferrotype);
   - planted bugs that fail `fe build` (exhaust);
   - corpora that must be rejected.
9. **Real data, not staged scenarios.** Shortlisted entries used mainnet transactions and real
   Permit2 bytecode. FeMP's "two planted bugs" did not carry the same weight.
10. **Bugs found in Fe and reported upstream.** Tensile filed 10 issues, five of them fixed.
    fevm-replay got a WebAssembly backend fix merged. Sparktest and Ferrotype filed issues.
    The blog names this for both top winners.
11. **One sharp claim, finished.** Sprawl lost:
    - Feracle has 12 ingots and three peer-to-peer stacks;
    - FeMP has 39k lines of Rust and 2.6k of Fe.

    Typed CEI, about 300 lines of library, made the shortlist.

### Docs and demo

12. **A first screen written for judges.** Tensile has "For a judge with five minutes",
    fevm-replay "For judges: one screen", and Sparktest "one line per criterion". Each
    number in them comes from a script.
13. **A video and a live demo with nothing to install.** All three winners have both.
    These help, but they are not enough: Leash, Dimension and FeMP had films and live sites
    and missed.
14. **Candid limitations and a full AI disclosure.** Two of the three winners say an AI
    assistant wrote most of the code. It did not count against them.

### What did not matter

- the number of lines (generated bulk does not count);
- the volume of documentation, or `AGENTS.md`-style scaffolding;
- gas comparisons on their own.

## Fe0 against these predictors

This reads the README at the judged commit `3553fb7`.

| Predictor | Fe0 |
|---|---|
| Rigor, differential tests | ✅ Strong. Fe0 is tested against Fe itself, on random and mutated programs, and the CLI, EVM and on-chain builds agree byte for byte. |
| Size and finish | ✅ 19.7k lines of Fe (shortlist median: 14.3k). |
| Limitations, AI disclosure | ✅ Both present. |
| A problem judges feel | ❌ "Fe has no specification" and "formalize in Lean" are the Fe team's problems. The payoff is deferred: "Fe0 has no Lean model yet". |
| Usefulness | ❌ The product is a smaller Fe, without generics, traits or references, whose code costs 1.43× Fe's gas. A builder has no reason to pick it over Fe. |
| Fe-specific value | ⚠️ The story is "Fe0 enforces Fe's rules", not "Fe's features make this possible". The `Source` effect is a good example of the latter, but it sits in the middle of the README. |
| Hook | ❌ It lists *where* the compiler runs, not *why that matters*. Compiling on chain reads as a stunt without a reason. |
| Real Ethereum data | ❌ None. |
| Upstream contribution shown | ❌ The README mentions neither the merged AArch64 native backend (argotorg/fe#1989) nor the bugs in `docs/WORKAROUNDS.md`. One Fe issue is linked. |
| Video, browser build, judges' screen | ❌ None of the three. The playground calls the Arbitrum contracts; it does not run the compiler in the browser. |

## Lessons for a next entry

- **Topic.** Pick a pain that Ethereum builders already have, where effects, const generics or
  multiple targets are the reason the solution works.
- **First screen.** Give the claim and a number, "try it in your browser, no install", a
  two-minute video, and a "For judges" table mapped to the rubric.
- **Proof.** Test against an independent reference on real data. Paste the compiler error that
  enforces the guarantee. Link each Fe bug you filed.
- **Fe0 itself.** The Fe team plans "Team Picks", some with extra prize money. They asked
  entries that missed the shortlist to make their case on Zulip, and they want a subset of Fe
  to formalize in Lean. Fe0 fits that goal better than it fit the jury's rubric. Lead the
  Zulip post with the Lean-ready subset, the AArch64 PR and the workaround bugs.
