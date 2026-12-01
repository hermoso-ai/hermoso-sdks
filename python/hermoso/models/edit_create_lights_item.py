from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="EditCreateLightsItem")


@_attrs_define
class EditCreateLightsItem:
    """
    Attributes:
        color (str | Unset):
        azimuth (float | Unset):
        elevation (float | Unset):
        brightness (float | Unset):
        diffuse (float | Unset):
    """

    color: str | Unset = UNSET
    azimuth: float | Unset = UNSET
    elevation: float | Unset = UNSET
    brightness: float | Unset = UNSET
    diffuse: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        azimuth = self.azimuth

        elevation = self.elevation

        brightness = self.brightness

        diffuse = self.diffuse

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if azimuth is not UNSET:
            field_dict["azimuth"] = azimuth
        if elevation is not UNSET:
            field_dict["elevation"] = elevation
        if brightness is not UNSET:
            field_dict["brightness"] = brightness
        if diffuse is not UNSET:
            field_dict["diffuse"] = diffuse

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color = d.pop("color", UNSET)

        azimuth = d.pop("azimuth", UNSET)

        elevation = d.pop("elevation", UNSET)

        brightness = d.pop("brightness", UNSET)

        diffuse = d.pop("diffuse", UNSET)

        edit_create_lights_item = cls(
            color=color,
            azimuth=azimuth,
            elevation=elevation,
            brightness=brightness,
            diffuse=diffuse,
        )

        edit_create_lights_item.additional_properties = d
        return edit_create_lights_item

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
