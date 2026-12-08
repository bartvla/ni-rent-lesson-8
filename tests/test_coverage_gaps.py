import pytest

from src.manager import Manager
from src.models import Parameters


def test_apartment_events_report():
    manager = Manager(Parameters())
    manager.load_additional_data()

    report = manager.generate_apartment_events_report('apart-polanka')
    assert len(report) == 3

    with pytest.raises(ValueError):
        manager.generate_apartment_events_report('apart-nieistniejacy')
