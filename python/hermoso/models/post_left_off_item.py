from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="PostLeftOffItem")


@_attrs_define
class PostLeftOffItem:
    """
    Attributes:
        channel (str | Unset):
        code (str | Unset):
        reason (str | Unset):
        fix (str | Unset):
    """

    channel: str | Unset = UNSET
    code: str | Unset = UNSET
    reason: str | Unset = UNSET
    fix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        code = self.code

        reason = self.reason

        fix = self.fix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if code is not UNSET:
            field_dict["code"] = code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if fix is not UNSET:
            field_dict["fix"] = fix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = d.pop("channel", UNSET)

        code = d.pop("code", UNSET)

        reason = d.pop("reason", UNSET)

        fix = d.pop("fix", UNSET)

        post_left_off_item = cls(
            channel=channel,
            code=code,
            reason=reason,
            fix=fix,
        )

        post_left_off_item.additional_properties = d
        return post_left_off_item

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
