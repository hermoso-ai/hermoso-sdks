from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field


T = TypeVar("T", bound="BoostAutomationCreateBoost")


@_attrs_define
class BoostAutomationCreateBoost:
    """dailyBudget (ad account currency), days (default 3), minPostAgeMinutes (default 120), and where it runs: countries
    (ISO codes), cities (names like "Austin, TX", or { key, radius, distanceUnit }; radius 10-50 miles or 17-80 km) and
    regions (names like "Texas", or { key }); and who it reaches: genders (all, men or women), ageMin and ageMax (13-65)
    and interests (Meta interest ids, or { id, name }, from find_meta_audiences type "adinterest"). Names are looked up
    on Meta when saved and stored with Meta's key; a name that is several places is refused with the options.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        boost_automation_create_boost = cls()

        boost_automation_create_boost.additional_properties = d
        return boost_automation_create_boost

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
