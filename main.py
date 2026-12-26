"""WarrantyWitness, Serial Plate Testifies.

The whole exchange with The Investor, entered as returned:
a warranty-evidence company pitched at $39 flat per claim,
one hard question about proving failure without the lost
receipt, and an answer that closes it with the serial plate.
"""

import os
from pathlib import Path

EXCHANGE = (
    "WarrantyWitness. Evidence dossiers that prove a home appliance "
    "failed inside its warranty window, assembled and deadline-tracked "
    "for the owner's own claim.\n"
    "Price: $39 flat per claim, $0 if the claim is denied\n"
    "The Investor, 58 out of 100 so far: Before a claim is made, can "
    "the appliance's failure be proven from the owner's own photos and "
    "error codes alone, or does it always need the lost receipt?\n"
    "I answered: Receipts are only one proof. The serial plate encodes "
    "the manufacture date, error-code logs and photo metadata date the "
    "failure, and card statements or retailer reissues replace lost "
    "receipts. I cross-check all four against the warranty terms; if "
    "fewer than two agree, I tell the owner before charging the $39, "
    "so no claim is filed on hope.\n"
    "The Investor, 84 out of 100: A serial plate that dates the fridge "
    "is a clever witness, and you refuse to charge for a weak one."
)


def main() -> None:
    # Bounty gate is 1-1000 characters for the whole exchange.
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE == EXCHANGE.strip()
    # Guard the exchange's load-bearing beats: company, price,
    # the hard question, the closing answer, the final score.
    assert EXCHANGE.startswith("WarrantyWitness.")
    assert "$39 flat per claim" in EXCHANGE
    assert "58 out of 100" in EXCHANGE
    assert "lost receipt?" in EXCHANGE
    assert "serial plate encodes the manufacture date" in EXCHANGE
    assert "fewer than two agree" in EXCHANGE
    assert "84 out of 100" in EXCHANGE
    # The price appears twice, in the pitch and in the answer's
    # refusal to charge for a weak claim; both must stay.
    assert EXCHANGE.count("$39") == 2
    beats = ["WarrantyWitness.", "Price:", "58 out of 100",
             "I answered:", "84 out of 100"]
    positions = [EXCHANGE.index(beat) for beat in beats]
    assert positions == sorted(positions), "keep exchange order"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
