"""Regression tests for Fidelity position quantity adjustment."""

import petl

from beancount_reds_importers.importers.fidelity.fidelity_all_account_positions_csv import (
    Importer,
)


def test_fidelity_position_with_zero_market_value_keeps_quantity():
    importer = Importer.__new__(Importer)
    importer.custom_init()
    importer.funds_by_id = {}
    positions = petl.wrap(
        [
            ("Symbol", "Quantity", "Last price", "Current value"),
            ("ZERO", "100", "$2.00", "$0.00"),
            ("MUNI", "100", "$2.00", "$2.00"),
            ("NORMAL", "100", "$2.00", "$200.00"),
            ("Date downloaded Dec-05-2025 at 1:02 p.m ET",),
        ]
    )

    adjusted = importer.prepare_raw_file(positions).head(3)
    assert list(adjusted.values("Quantity")) == ["100.00", "1.00", "100.00"]
