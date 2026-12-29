import re

from cvbuilder.models import Base, Field
from cvbuilder.models.identity.contact import Contact


@Base.doc("Personal details that identify the CV owner")
class Identity(Base):
    first_name: str = Field(description="Given name(s) of the person")
    family_name: str = Field(
        description="Family name(s) of the person; all but the last are abbreviated when shortened"
    )
    shorten_name: bool = Field(
        True,
        description="Abbreviate all but the last family name in the CV heading "
        "(e.g. John R. Doe); set to false to print the full name",
    )
    family_name_first: bool = Field(
        False,
        description="Write the family name before the given name, as in Japanese; can be "
        "set per language (e.g. family_name_first.ja = true). Katakana names are joined "
        "with a middle dot unless this is set",
    )
    contact: Contact | None = Field(
        None, description="Contact details shown below the CV title"
    )

    def _shorten_family_name(self) -> str:
        *names, last = self.family_name.split()
        shortened = []
        for name in names:
            if name[0].isupper():
                shortened.append(f"{name[0]}.")
            elif not name[0].islower():  # Scripts without case have no initials
                shortened.append(name)
        return " ".join([*shortened, last])

    def get_full_name(self, shorten: bool = False) -> str:
        family_name = self._shorten_family_name() if shorten else self.family_name
        if self.family_name_first:
            return f"{family_name} {self.first_name}"
        full_name = f"{self.first_name} {family_name}"
        # NOTE: Foreign names in katakana have their parts separated by a middle dot
        if re.fullmatch(r"[ァ-ヺー・\s]+", full_name):
            return "・".join(full_name.split())
        return full_name
