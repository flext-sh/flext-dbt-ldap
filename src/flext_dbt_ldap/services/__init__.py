# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Ldap.services package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_ldap.services.client import FlextDbtLdapClient
    from flext_dbt_ldap.services.sync import FlextDbtLdapSync


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextDbtLdapClient": ".client",
    "FlextDbtLdapSync": ".sync",
}
__all__ = ("FlextDbtLdapClient", "FlextDbtLdapSync")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
