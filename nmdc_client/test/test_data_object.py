# -*- coding: utf-8 -*-
import logging
from unittest.mock import patch

from nmdc_client import DataObjectSearch
from nmdc_client.config import API_BASE_URL

logger = logging.getLogger(__name__)


def test_get_data_objects_for_study_inclusion_flags():
    do_search = DataObjectSearch(api_base_url=API_BASE_URL)
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = []

        do_search.get_data_objects_for_study(
            "nmdc:sty-11-example",
            include_superseded=True,
            include_failed=False,
        )

    assert mock_get.call_args.kwargs["params"] == {
        "include_superseded": True,
        "include_failed": False,
    }


def test_get_data_objects_for_study():
    """
    Test the get_data_objects_for_study method.
    """
    do_search = DataObjectSearch(api_base_url=API_BASE_URL)

    study_id = "nmdc:sty-11-aygzgv51"
    results = do_search.get_data_objects_for_study(study_id)
    logger.debug(f"Results: {results}")
    assert results
    assert len(results) > 0
    assert "data_objects" in results[0]


def test_get_data_objects_for_studies():
    """
    Test that the deprecated plural method forwards the inclusion flags.
    """
    do_search = DataObjectSearch(api_base_url=API_BASE_URL)
    study_id = "nmdc:sty-11-aygzgv51"
    expected_results = [{"data_objects": []}]
    with patch.object(
        do_search, "get_data_objects_for_study", return_value=expected_results
    ) as mock_get_data_objects:
        results = do_search.get_data_objects_for_studies(study_id)

    assert results == expected_results
    mock_get_data_objects.assert_called_once_with(
        study_id, include_superseded=True, include_failed=True
    )
