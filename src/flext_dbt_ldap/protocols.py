# AUTO-GENERATED FILE — Regenerate with: make check
"""DBT LDAP protocols for FLEXT ecosystem.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_ldap import FlextLdapProtocols
from flext_meltano import FlextMeltanoProtocols

from flext_dbt_ldap._protocols import (
    FlextDbtLdapProtocolsBase,
    FlextDbtLdapProtocolsConfig,
    FlextDbtLdapProtocolsDbt,
    FlextDbtLdapProtocolsDimensions,
    FlextDbtLdapProtocolsResults,
    FlextDbtLdapProtocolsSchema,
    FlextDbtLdapProtocolsShared,
)


class FlextDbtLdapProtocols(FlextMeltanoProtocols, FlextLdapProtocols):
    """DBT LDAP protocols extending LDAP and Meltano protocols."""

    class DbtLdap(
        FlextDbtLdapProtocolsBase,
        FlextDbtLdapProtocolsDbt,
        FlextDbtLdapProtocolsDimensions,
        FlextDbtLdapProtocolsResults,
        FlextDbtLdapProtocolsSchema,
        FlextDbtLdapProtocolsShared,
        FlextDbtLdapProtocolsConfig,
    ):
        """DBT domain protocols."""


p = FlextDbtLdapProtocols
__all__: list[str] = ["FlextDbtLdapProtocols", "p"]
