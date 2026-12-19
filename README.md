<table>
  <tr>
    <td><img src="https://raw.githubusercontent.com/wispsy/wispsy/main/docs/assets/wispsy-avatar.png" width="75" alt="" /></td>
    <td>
      <h1>wispsy</h1>
      <a href="https://github.com/wispsy/wispsy/actions/workflows/tests.yml"><img src="https://img.shields.io/badge/CI%20%F0%9F%8D%91-private-blue" alt="CI 🍑 | private" /></a>
      <a href="https://pypi.org/project/wispsy/"><img src="https://img.shields.io/pypi/v/wispsy" alt="pypi | version" /></a>
      <a href="#quickstart"><img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="python | 3.11+" /></a>
    </td>
  </tr>
</table>

Independent Python tools, composed through explicit capability and data contracts.

This repository holds the ecosystem plan and executable reference workflows.
Each library keeps its own purpose, dependencies, supported Python versions and
release schedule.

[Release status](https://github.com/wispsy/wispsy/blob/main/docs/releases/STATUS.md) compares actual PyPI versions with each
main branch. [Wispsy Releases](https://github.com/orgs/wispsy/projects/31) tracks
publication, dependency adoption and [release policy](https://github.com/wispsy/wispsy/blob/main/docs/releases/POLICY.md).

Read the [implementation plan](IMPLEMENTATION_PLAN.md) and
[Wispsy Composition Project](https://github.com/orgs/wispsy/projects/23) for
architecture, acceptance criteria and dependencies.

[Function Sequence](https://github.com/wispsy/function-sequence) owns independent
pipelines, passive JSON/TOML documents, sequential execution and recovery.
[Hidden Moves](https://github.com/wispsy/hidden-moves) supplies explicit selected
capabilities and optional composition adapters. Both support Python 3.11+;
Function Sequence's optional Carets frontend requires Python 3.14+.
[Hypnosis](https://github.com/wispsy/hypnosis) is the first adopter of their 0.2.0
release line. See the [consolidation contract](https://github.com/wispsy/wispsy/blob/main/docs/function-sequence-consolidation.md).

## Quickstart

In a compatible [Evok](https://github.com/wispsy/evok) project, run
`ev add wispsy` followed by `ev install`.

The Wispsy base preview remains `0.1.0a1`, Python 3.11+, with no runtime dependencies.
Its older optional runtime profiles and Peaches adoption are deferred in
[FS-FOLLOW-01](https://github.com/wispsy/wispsy/issues/57). Those profiles retain
retired dependency requirements and are not qualified against the new release line.
CI qualifies the base package and inventory; historical optional-profile jobs
remain deferred with that task. The base reference remains independently installable:

```sh
python -m pip install "wispsy==0.1.0a2"
wispsy-reference ' Hello   WORLD '
```

For development from this checkout:

```sh
uv sync --locked
uv run wispsy-reference ' Hello   WORLD '
uvx --from "evok==0.8.0" ev build --backend declared --dist dist
python scripts/check_distribution.py dist
```

The [reference workflow guide](https://github.com/wispsy/wispsy/blob/main/docs/reference-workflow.md) demonstrates the same
functions through Python, selected catalog calls and actual shell pipes, and
explains how to reproduce isolated wheel/source qualification.

The historical [lifecycle reference](https://github.com/wispsy/wispsy/blob/main/docs/lifecycle-reference.md) records the
prior preview. Current composition and recovery contracts belong to Function Sequence.

The [table reference](https://github.com/wispsy/wispsy/blob/main/docs/tabular-reference.md) preserves typed rows through
Headless Spreadsheets and detached Markdown presentation. The
[profile qualification](https://github.com/wispsy/wispsy/blob/main/docs/profile-qualification.md) records dependency direction,
limits and installed cross-platform evidence. `wispsy.composition.text_workflow_document`
retains the prior passive schema-1 data. Function Sequence explicitly decodes that
data; adoption by the Wispsy runtime remains deferred.


[Cohesion Block B](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/IMPLEMENTATION_PLAN.md) develops
Thoughtform model definitions, the Hypnosis harness and Carets application,
Paracosm worlds, and reusable terminal application composition toward a future
Warewolf hub. The [Project](https://github.com/orgs/wispsy/projects/28) tracks its
owning tasks and explicit integration, model/data and release decisions.

The optional Python 3.14+ [installed family profile](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/qualification.md)
qualifies real Transformer-to-terminal output, world rules and generated terminal
commands from immutable independent sources. Native POSIX interaction is checked
separately from Windows headless compatibility.


The [Hero homegrown training chapter](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/hero-training.md)
selects Hero and Hero Coding, independent Engl lexical/dependency records,
reviewed data sources, progressive curricula and reproducible local training.
New source selections remain owner-reviewed; the first pilot is bounded to
15 minutes. Ollama and externally connected tools remain a later path.

The separate [homegrown training profile](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/hero-qualification.md)
qualifies Engl, named Hero models, approved corpus preparation, numerical resume,
persistent jobs and specialization. [Source proposals](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/source-proposals.md)
keep future materials and runtime decisions explicit. The independent
[balanced session profile](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/hero-session-qualification.md)
adds selected vault/tutorials, Python docs/wiki snapshots, source quotas and
checkpoint collections. Experimental checkpoints stay local; sanitized
measurements are published separately.

The selected Hypnosis/Carets application family has a separate [qualification profile](https://github.com/wispsy/wispsy/blob/main/docs/cohesion-block-b/application-qualification.md), preserving historical terminal/world and Hero source pins.

Historical preview qualification uses the `release-*.json` manifests in
`docs/cohesion-block-b/`. Original source-pinned manifests remain historical
records. Those recorded release profiles retain their original index versions, including Paracosm;
they are not current consolidation qualification.
See [release qualification](https://github.com/wispsy/wispsy/blob/main/docs/releases/QUALIFICATION.md) for the publication gate.
