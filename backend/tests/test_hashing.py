from orion.duplicates.hashing import sha256_bytes


def test_sha256_bytes_is_stable() -> None:
    assert (
        sha256_bytes(b"orion")
        == "a925617886e8799cc5be05aee17f9b70fa3e91370a471e06c21277c10804d0dc"
    )
