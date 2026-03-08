from audiocraft.bazzite_link.updates import is_newer_version


def test_is_newer_version_true():
    assert is_newer_version("1.2.3", "1.3.0")


def test_is_newer_version_false():
    assert not is_newer_version("2.0.0", "1.9.9")
