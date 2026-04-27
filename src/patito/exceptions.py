"""Exceptions used by patito."""

from collections.abc import Generator, Sequence
from typing import (
    TYPE_CHECKING,
    Any,
    Optional,
    TypedDict,
    Union,
)

from patito._pydantic.repr import Representation

if TYPE_CHECKING:
    from pydantic import BaseModel

    Loc = tuple[Union[int, str], ...]

    class _ErrorDictRequired(TypedDict):
        loc: Loc
        msg: str
        type: str

    class ErrorDict(_ErrorDictRequired, total=False):
        ctx: dict[str, Any]

    from patito._pydantic.repr import ReprArgs


__all__ = "ErrorWrapper", "DataFrameValidationError"


class ErrorWrapper(Representation):
    """Error handler for nicely accumulating errors."""

    __slots__ = "exc", "_loc"

    def __init__(self, exc: Exception, loc: Union[str, "Loc"]) -> None:
        """Wrap an error in an ErrorWrapper."""
        self.exc = exc
        self._loc = loc

    def loc_tuple(self) -> "Loc":
        """Represent error as tuple."""
        pass

    def __repr_args__(self) -> "ReprArgs":
        """Pydantic repr."""
        return [("exc", self.exc), ("loc", self.loc_tuple())]


# ErrorList is something like Union[List[Union[List[ErrorWrapper], ErrorWrapper]], ErrorWrapper]
# but recursive, therefore just use:
ErrorList = Union[Sequence[Any], ErrorWrapper]


class DataFrameValidationError(Representation, ValueError):
    """Parent error for DataFrame validation errors."""

    __slots__ = "raw_errors", "model", "_error_cache"

    def __init__(self, errors: Sequence[ErrorList], model: type["BaseModel"]) -> None:
        """Create a dataframe validation error."""
        self.raw_errors = errors
        self.model = model
        self._error_cache: Optional[list[ErrorDict]] = None

    def errors(self) -> list["ErrorDict"]:
        """Get list of errors."""
        pass

    def __str__(self) -> str:
        """String reprentation of error."""
        errors = self.errors()
        no_errors = len(errors)
        return (
            f"{no_errors} validation error{'' if no_errors == 1 else 's'} for {self.model.__name__}\n"
            f"{display_errors(errors)}"
        )

    def __repr_args__(self) -> "ReprArgs":
        """Pydantic repr."""
        return [("model", self.model.__name__), ("errors", self.errors())]


def display_errors(errors: list["ErrorDict"]) -> str:
    pass


def _display_error_loc(error: "ErrorDict") -> str:
    pass


def _display_error_type_and_ctx(error: "ErrorDict") -> str:
    pass


def flatten_errors(
    errors: Sequence[Any], loc: Optional["Loc"] = None
) -> Generator["ErrorDict", None, None]:
    pass


def error_dict(exc: Exception, loc: "Loc") -> "ErrorDict":
    pass


_EXC_TYPE_CACHE: dict[type[Exception], str] = {}


def get_exc_type(cls: type[Exception]) -> str:
    # slightly more efficient than using lru_cache since we don't need to worry about the cache filling up
    pass


def _get_exc_type(cls: type[Exception]) -> str:
    pass


class WrongColumnsError(TypeError):
    """Validation exception for column name mismatches."""


class MissingColumnsError(WrongColumnsError):
    """Exception for when a dataframe is missing one or more columns."""


class SuperfluousColumnsError(WrongColumnsError):
    """Exception for when a dataframe has one ore more non-specified columns."""


class MissingValuesError(ValueError):
    """Exception for when a dataframe has non-nullable columns with nulls."""


class ColumnDTypeError(TypeError):
    """Exception for when a dataframe has one or more columns with wrong dtypes."""


class RowValueError(ValueError):
    """Exception for when a dataframe has a row with a impermissible value."""


class RowDoesNotExist(RuntimeError):
    """Exception for when a single row was expected, but none were returned."""


class MultipleRowsReturned(RuntimeError):
    """Exception for when a single row was expected, but several were returned."""
