from typing import Literal

from cvbuilder.localization import LOCALES
from cvbuilder.models import Base, Field
from cvbuilder.models.meta.overrides import Overrides


@Base.doc("Settings that customize how the CV is rendered")
class Meta(Base):
    languages: list[Literal[LOCALES]] | None = Field(
        None,
        description="Languages to build every profile in; any value can then be a table "
        'with a translation per language (e.g. role.en = "Developer")',
    )
    overrides: Overrides | None = Field(
        None, description="Optional overrides applied to template values"
    )
