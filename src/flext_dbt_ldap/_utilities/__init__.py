# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Ldap. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_ldap._utilities.entry import FlextDbtLdapUtilitiesEntry
    from flext_dbt_ldap._utilities.integration import FlextDbtLdapUtilitiesIntegration
    from flext_dbt_ldap._utilities.macros import FlextDbtLdapUtilitiesMacros


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextDbtLdapUtilitiesEntry": ".entry",
    "FlextDbtLdapUtilitiesIntegration": ".integration",
    "FlextDbtLdapUtilitiesMacros": ".macros",
}
__all__ = (
    "FlextDbtLdapUtilitiesEntry",
    "FlextDbtLdapUtilitiesIntegration",
    "FlextDbtLdapUtilitiesMacros",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
