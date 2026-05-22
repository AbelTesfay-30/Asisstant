from pydantic import BaseModel, Field


class UserPreferenceRead(BaseModel):
    model_config = {"from_attributes": True}

    preferred_industries: list[str] = Field(default_factory=list)
    preferred_company_sizes: list[str] = Field(default_factory=list)
    target_roles: list[str] = Field(default_factory=list)
    preferred_styles: list[str] = Field(default_factory=list)
    high_converting_services: list[str] = Field(default_factory=list)
    rejected_patterns: list[str] = Field(default_factory=list)


class UserPreferenceUpdate(UserPreferenceRead):
    pass
