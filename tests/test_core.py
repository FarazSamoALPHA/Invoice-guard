
import core
import sample


def test_finds_problems():
    data = core.check(*sample.make_data()).set_index("invoice_id")
    assert "Quantity" in data.loc["INV0", "issues"]
    assert "Duplicate" in data.loc["INV-COPY", "issues"]
    assert data.loc["INV2", "issues"] == ""


