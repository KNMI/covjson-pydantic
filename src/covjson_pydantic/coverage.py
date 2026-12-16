import sys

if sys.version_info < (3, 9):
    from typing_extensions import Annotated
else:
    from typing import Annotated

from typing import Dict
from typing import List
from typing import Literal
from typing import Optional
from typing import Union

from pydantic import AnyUrl
from pydantic import Field
from pydantic import SerializeAsAny

from .base_models import CovJsonBaseModel
from .domain import Domain
from .domain import DomainType
from .ndarray import NdArrayFloat
from .ndarray import NdArrayInt
from .ndarray import NdArrayStr
from .ndarray import TiledNdArray
from .parameter import Parameters
from .parameter import ParameterGroup
from .reference_system import ReferenceSystemConnectionObject

NdArrayTypes = Annotated[Union[NdArrayFloat, NdArrayInt, NdArrayStr], Field(discriminator="dataType")]
# Both for speed with large arrays:
# - left_to_right: in the default "smart" mode, pydantic validates the matching NdArray more than once, which
#   doubles the time to parse large arrays. The branches don't overlap ('type' differs), so order is safe.
# - SerializeAsAny: serialise each range with its own type's serialiser. The union serialiser first checks
#   which branch matches, which takes an extra pass over all values (~50% slower). On pydantic < 2.6 SerializeAsAny
#   is slower instead, hence the minimum pydantic version.
RangeTypes = SerializeAsAny[Annotated[Union[NdArrayTypes, TiledNdArray, AnyUrl], Field(union_mode="left_to_right")]]


class Coverage(CovJsonBaseModel, extra="allow"):
    id: Optional[str] = None
    type: Literal["Coverage"] = "Coverage"
    domain: Domain
    parameters: Optional[Parameters] = None
    parameterGroups: Optional[List[ParameterGroup]] = None  # noqa: N815
    ranges: Dict[str, RangeTypes]


class CoverageCollection(CovJsonBaseModel, extra="allow"):
    type: Literal["CoverageCollection"] = "CoverageCollection"
    domainType: Optional[DomainType] = None  # noqa: N815
    coverages: List[Coverage]
    parameters: Optional[Parameters] = None
    parameterGroups: Optional[List[ParameterGroup]] = None  # noqa: N815
    referencing: Optional[List[ReferenceSystemConnectionObject]] = None
