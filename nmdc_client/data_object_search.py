# -*- coding: utf-8 -*-

import logging
from typing import Optional

import requests
from deprecated import deprecated

from nmdc_client.collection_search import CollectionSearch
from nmdc_client.config import API_BASE_URL
from nmdc_client.decorators import has_deprecated_parameter

logger = logging.getLogger(__name__)


@has_deprecated_parameter("env", reason="Use ``api_base_url`` instead.")
class DataObjectSearch(CollectionSearch):
    """
    Class to interact with the NMDC API to search for records within the ``data_object_set`` collection.
    """

    def __init__(
        self,
        api_base_url: str = API_BASE_URL,
        env: str = "",
        include_superseded_records: bool = True,
    ):
        super().__init__(
            collection_name="data_object_set",
            api_base_url=api_base_url,
            env=env,
            include_superseded_records=include_superseded_records,
        )

    @has_deprecated_parameter("max_page_size", reason="It has no effect.")
    @deprecated(reason="Use ``get_data_objects_for_study`` instead.", version="0.7.0")
    def get_data_objects_for_studies(
        self,
        study_id: str,
        max_page_size: Optional[int] = None,
        include_superseded: bool = True,
        include_failed: bool = True,
    ) -> list[dict]:
        """
        Deprecated alias for `get_data_objects_for_study`.

        !!! warning "Deprecated"

            Deprecated since version 0.7.0. Use `get_data_objects_for_study` instead.
        """
        _ = max_page_size
        return self.get_data_objects_for_study(
            study_id,
            include_superseded=include_superseded,
            include_failed=include_failed,
        )

    def get_data_objects_for_study(
        self,
        study_id: str,
        include_superseded: bool = True,
        include_failed: bool = True,
    ) -> list[dict]:
        """
        Get all data objects related to the specified study.

        Parameters
        ----------
        study_id
            The ID of the study.
        include_superseded
            Whether to include superseded workflow executions and data objects.
        include_failed
            Whether to include failed planned processes.

        Returns
        -------
        list[dict]
            The data objects.

        Raises
        ------
        RuntimeError
            If the API request fails.
        """

        url = f"{self.api_base_url}/data_objects/study/{study_id}"
        try:
            response = requests.get(
                url,
                params={
                    "include_superseded": include_superseded,
                    "include_failed": include_failed,
                },
                headers=self._build_http_request_headers(),
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            logger.error("API request failed", exc_info=True)
            raise RuntimeError("Failed to get data_objects from NMDC API") from e
        else:
            logging.debug(
                f"API request response: {response.json()}\n API Status Code: {response.status_code}"
            )

        results = response.json()

        return results
