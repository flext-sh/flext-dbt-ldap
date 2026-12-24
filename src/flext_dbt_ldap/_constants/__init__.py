# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Ldap. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_ldap._constants.attributes import FlextDbtLdapConstantsAttributes
    from flext_dbt_ldap._constants.base import FlextDbtLdapConstantsBase
    from flext_dbt_ldap._constants.search import FlextDbtLdapConstantsSearch
    from flext_dbt_ldap._constants.transformation import (
        FlextDbtLdapConstantsTransformation,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextDbtLdapConstantsAttributes": ".attributes",
    "FlextDbtLdapConstantsBase": ".base",
    "FlextDbtLdapConstantsSearch": ".search",
    "FlextDbtLdapConstantsTransformation": ".transformation",
}
__all__ = (
    "FlextDbtLdapConstantsAttributes",
    "FlextDbtLdapConstantsBase",
    "FlextDbtLdapConstantsSearch",
    "FlextDbtLdapConstantsTransformation",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
