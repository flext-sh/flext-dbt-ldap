"""FLEXT DBT LDAP settings — namespaced under ``settings.DbtLdap``.

Universal fields via MRO; project fields in the ``DbtLdap`` group with simple
scalar types (env-settable).

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Annotated

from flext_ldap import FlextLdapSettings
from flext_meltano import FlextMeltanoSettings, m

# NOTE (multi-agent): mro-rn88 — inherit FlextLdapSettings so LDAP connection scalars
# come from settings.Ldap.* (SSOT); FlextMeltanoSettings adds the dbt/meltano surface.
from pydantic_settings import SettingsConfigDict


def _empty_list_str() -> list[str]:
    return []


def _empty_dict_str_str() -> Mapping[str, str]:
    return {}


class FlextDbtLdapSettings(FlextLdapSettings, FlextMeltanoSettings):
    """DBT LDAP settings; connection via ``Ldap.*``, dbt knobs via ``DbtLdap.*``."""

    model_config = SettingsConfigDict(
        env_prefix="FLEXT_DBT_LDAP_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    class _DbtLdap(m.BaseModel):
        """dbt-LDAP knobs only (LDAP connection lives in ``Ldap``)."""

        ldap_base_dn: Annotated[str, m.Field(description="LDAP base DN")] = (
            "dc=example,dc=com"
        )
        dbt_project_dir: Annotated[
            str, m.Field(description="Path to DBT project directory")
        ] = "."
        min_quality_threshold: Annotated[
            float,
            m.Field(
                ge=0.0,
                le=1.0,
                description="Minimum data quality score threshold",
            ),
        ] = 0.8
        required_attributes: Annotated[
            list[str],
            m.Field(
                description="Required LDAP attributes for validation",
            ),
        ] = m.Field(default_factory=_empty_list_str)
        ldap_attribute_mapping: Annotated[
            Mapping[str, str],
            m.Field(
                description="Mapping of LDAP attributes to DBT model attributes",
            ),
        ] = m.Field(default_factory=_empty_dict_str_str)
        ldap_schema_mapping: Annotated[
            Mapping[str, str],
            m.Field(
                description="Mapping of LDAP schemas to DBT tables",
            ),
        ] = m.Field(default_factory=_empty_dict_str_str)

    if TYPE_CHECKING:
        DbtLdap: _DbtLdap
    else:
        DbtLdap: _DbtLdap = m.Field(
            default_factory=_DbtLdap,
            description="Namespaced dbt-LDAP settings.",
        )


settings: FlextDbtLdapSettings
"""The process-wide validated settings singleton; resolved on first read."""


def __getattr__(name: str) -> FlextDbtLdapSettings:
    """Resolve the settings singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "settings":
        return FlextDbtLdapSettings.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextDbtLdapSettings", "settings"]
