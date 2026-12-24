# AGENTS.md — flext-dbt-ldap

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_dbt_ldap` · deps: `flext-cli`, `flext-core`, `flext-ldap`,
`flext-ldif`, `flext-meltano`

## Overview

dbt models for LDAP data transformation. Thin driver over `flext-meltano` dbt runner
(ADR-006).

## Structure

```text
src/flext_dbt_ldap/
├── api.py            # FlextDbtLdap (.execute)
├── base.py
├── services/         # client.py (FlextDbtLdapClient), sync.py
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _constants/ _models/ _utilities/
```

## Code Map

| Symbol               | Kind  | Location             | Role                                      |
| -------------------- | ----- | -------------------- | ----------------------------------------- |
| `FlextDbtLdap`       | class | `api.py`             | facade (`execute`)                        |
| `FlextDbtLdapClient` | class | `services/client.py` | `run_full_pipeline`, `transform_with_dbt` |

## Conventions (specific to this package)

- dbt connection profiles are **typed `m.*` models**, not dict roundtrips.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make check
make test # tests/{unit,e2e,generic}
```
