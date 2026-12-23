"""FLEXT DBT LDAP — unified facade via MRO composition.

All service methods available directly on FlextDbtLdap via MRO.
No internal delegation, no factory wrappers.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import override

from flext_meltano import FlextMeltanoDbtServiceBase

import flext_dbt_ldap
from flext_dbt_ldap import FlextDbtLdapSettings, p, r, t
from flext_dbt_ldap.services import FlextDbtLdapSync


class FlextDbtLdap(FlextDbtLdapSync):
    """Unified DBT LDAP facade — MRO-composed from service mixins.

    All extraction, transformation, sync, and validation methods
    are directly available via MRO. No wrappers, no delegation.
    """

    def __init__(self, settings: FlextDbtLdapSettings | None = None) -> None:
        """Initialize the facade and wire all mixin state.

        Args:
            settings: Typed settings override, or None to resolve the global
                ``FlextDbtLdapSettings`` singleton.

        """
        # NOTE (multi-agent): mro-rn88 — resolve to the global settings singleton
        # when no override is supplied so create_ldap_api always receives a
        # concrete settings.
        effective_settings = settings or FlextDbtLdapSettings.fetch_global()
        FlextMeltanoDbtServiceBase.__init__(self, settings=effective_settings)
        object.__setattr__(self, "_ldap_api", self.create_ldap_api(effective_settings))
        object.__setattr__(self, "_sync_state_file", self._resolve_sync_state_file())
        object.__setattr__(self, "_sync_bookmarks", self._load_sync_state())

    @override
    def execute(self) -> p.Result[t.JsonMapping]:
        """Execute DBT LDAP service — verify readiness.

        Returns:
            The resulting ``p.Result[t.JsonMapping]``.

        """
        return r[t.JsonMapping].ok(
            (flext_dbt_ldap.settings).model_dump(exclude_none=True)
        )


dbt_ldap: FlextDbtLdap
"""The process-wide dbt_ldap facade singleton; resolved on first read."""


def __getattr__(name: str) -> FlextDbtLdap:
    """Resolve the dbt_ldap singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "dbt_ldap":
        return FlextDbtLdap.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextDbtLdap", "dbt_ldap"]
