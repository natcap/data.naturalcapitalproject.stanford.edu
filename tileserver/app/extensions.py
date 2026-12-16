"""Factory extensions.

app/extensions.py

"""

import rasterio
from attrs import define
from fastapi import Depends
from rio_tiler.constants import WGS84_CRS
from rio_tiler.models import Bounds
from rio_tiler.utils import CRS_to_uri
from titiler.core.dependencies import CRSParams
from titiler.core.factory import FactoryExtension
from titiler.core.factory import TilerFactory


@define
class boundsExtension(FactoryExtension):
    """Add the /bounds endpoint that titiler 0.25 removed.

    Someone outside of our GitHub org still calls /cog/bounds, so this keeps
    that working.  The endpoint is copied from titiler 0.19's
    ``TilerFactory.bounds`` so that the response is unchanged.
    """

    def register(self, factory: TilerFactory):
        @factory.router.get(
            "/bounds",
            response_model=Bounds,
            responses={200: {"description": "Return dataset's bounds."}},
        )
        def bounds(
            src_path=Depends(factory.path_dependency),
            reader_params=Depends(factory.reader_dependency),
            crs=Depends(CRSParams),
            env=Depends(factory.environment_dependency),
        ):
            """Return the bounds of the COG."""
            with rasterio.Env(**env):
                with factory.reader(src_path, **reader_params.as_dict()) as src_dst:
                    crs = crs or WGS84_CRS
                    return {
                        "bounds": src_dst.get_geographic_bounds(crs),
                        "crs": CRS_to_uri(crs) or crs.to_wkt(),
                    }
