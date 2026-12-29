from cvbuilder.localization import LOCALES
from cvbuilder.models import Base, Field
from cvbuilder.models.meta.overrides import Overrides


@Base.doc("Settings that customize how the CV is rendered")
class Meta(Base):
    languages: list[str] | None = Field(
        None,
        description="Languages to build every profile in "
        f"(supported: {', '.join(LOCALES)}); any value can then be a table with a "
        'translation per language (e.g. role.en = "Developer")',
    )
    overrides: Overrides | None = Field(
        None, description="Optional overrides applied to template values"
    )
