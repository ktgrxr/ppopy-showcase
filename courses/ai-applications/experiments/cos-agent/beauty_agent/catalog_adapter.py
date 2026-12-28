"""Catalog adapter interface with synthetic default and neutralized Aurora stub."""
from __future__ import annotations

from copy import deepcopy
from typing import Protocol

from .contracts import OwnedProduct
from .runtime_contracts import ToolLookupResult

DEFAULT_SYNTHETIC_CATALOG: dict[str, dict] = {
    "synthetic-cleanser-a": {
        "product_id": "synthetic-cleanser-a",
        "name": "합성 순한 폼클렌저 A",
        "brand": "합성 브랜드",
        "aliases": ["순한 폼클렌저 A", "합성 폼클렌저 A"],
        "version": "1.0.0",
        "category": "cleanser",
        "label_guidance": "미온수로 거품을 내어 손으로 부드럽게 세안한 뒤 헹굽니다.",
        "evidence_ref": "catalog:synthetic-cleanser-a@1.0.0",
    },
    "synthetic-moisturizer-a": {
        "product_id": "synthetic-moisturizer-a",
        "name": "합성 장벽 보습 크림 A",
        "brand": "합성 브랜드",
        "aliases": ["장벽 크림 A", "합성 보습 크림 A"],
        "version": "1.0.0",
        "category": "moisturizer",
        "label_guidance": "세안 직후 적당량을 피부에 부드럽게 펴 바릅니다.",
        "evidence_ref": "catalog:synthetic-moisturizer-a@1.0.0",
    },
}


class CatalogAdapter(Protocol):
    """Read-only product catalog lookup contract."""

    def lookup_by_id(self, product: OwnedProduct) -> ToolLookupResult: ...

    def search_by_name(self, query_text: str) -> ToolLookupResult: ...


class SyntheticCatalogAdapter:
    """Offline synthetic catalog used when no external DB is configured."""

    def __init__(self, records: dict[str, dict] | None = None):
        self.records = deepcopy(records) if records is not None else deepcopy(DEFAULT_SYNTHETIC_CATALOG)

    def lookup_by_id(self, product: OwnedProduct) -> ToolLookupResult:
        record = self.records.get(product.product_id)
        if record is None or not product.confirmed:
            return ToolLookupResult(
                tool_name="product_catalog",
                query_key=product.product_id,
                status="not_found",
                source="synthetic_catalog",
                data={"confirmed": product.confirmed, "requested_version": product.version},
                error_reason="unregistered_or_unconfirmed_product",
            )
        return ToolLookupResult(
            tool_name="product_catalog",
            query_key=product.product_id,
            status="found",
            source="synthetic_catalog",
            version=str(record["version"]),
            data=deepcopy(record),
        )

    def search_by_name(self, query_text: str) -> ToolLookupResult:
        needle = query_text.strip().casefold()
        if not needle:
            return ToolLookupResult(
                tool_name="product_catalog",
                query_key="empty",
                status="not_found",
                source="synthetic_catalog",
                error_reason="empty_query",
            )
        for record in self.records.values():
            candidates = [record.get("name", ""), record.get("product_id", ""), *record.get("aliases", [])]
            if any(needle in str(c).casefold() or str(c).casefold() in needle for c in candidates if c):
                return ToolLookupResult(
                    tool_name="product_catalog",
                    query_key=query_text,
                    status="found",
                    source="synthetic_catalog",
                    version=str(record.get("version", "unknown")),
                    data={**deepcopy(record), "confirmed_ownership": False},
                )
        return ToolLookupResult(
            tool_name="product_catalog",
            query_key=query_text,
            status="not_found",
            source="synthetic_catalog",
            data={"confirmed_ownership": False},
            error_reason="product_not_in_synthetic_catalog",
        )


class AuroraCatalogAdapter:
    """Neutralized stub for the private AWS Aurora catalog adapter.

    The production SQL schema and RDS Data API integration are excluded from
    the public portfolio showcase; use `SyntheticCatalogAdapter` instead.
    """

    def __init__(self, **_kwargs):
        self.configured = False

    def is_configured(self) -> bool:
        return False

    def lookup_by_id(self, product: OwnedProduct) -> ToolLookupResult:
        return ToolLookupResult(
            tool_name="product_catalog",
            query_key=product.product_id,
            status="failed",
            source="aurora_stub",
            error_reason="aurora_backend_excluded_in_showcase",
        )

    def search_by_name(self, query_text: str) -> ToolLookupResult:
        return ToolLookupResult(
            tool_name="product_catalog",
            query_key=query_text.strip() or "empty",
            status="failed",
            source="aurora_stub",
            error_reason="aurora_backend_excluded_in_showcase",
            data={"confirmed_ownership": False},
        )
