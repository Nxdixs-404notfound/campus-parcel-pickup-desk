"""A parcel waiting for pickup at the campus mailroom.

Finish the TODO bodies. Do not change public names, signatures, or doctests.
Run: python -m doctest -v parcel.py
"""


class Parcel:
    """One parcel with a tracking ID, an owner, and pickup status.

    Use non-public instance attributes (leading underscore) internally.
    Public properties below are read-only.

    >>> p = Parcel('  PK-10  ', '  Mali  ')
    >>> (p.tracking_id, p.owner, p.collected)
    ('PK-10', 'Mali', False)
    >>> str(p)
    'PK-10 | Mali | pending'
    """

    def __init__(self, tracking_id: str, owner: str):
        """Strip surrounding whitespace; reject empty/non-string values.

        Raise ValueError if either input is not a nonempty string
        after stripping whitespace.

        >>> Parcel('', 'Mali')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        >>> Parcel('PK-10', '   ')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        """
        if not isinstance(tracking_id, str) or not isinstance(owner, str):
            raise ValueError("tracking_id and owner must be nonempty strings")
        tid = tracking_id.strip()
        own = owner.strip()
        if not tid or not own:
            raise ValueError("tracking_id and owner must be nonempty strings")
        self._tracking_id = tid
        self._owner = own
        self._collected = False

    @property
    def tracking_id(self) -> str:
        """Read-only normalized tracking ID.

        >>> Parcel(' PK-2 ', 'Nok').tracking_id
        'PK-2'
        """
        return self._tracking_id

    @property
    def owner(self) -> str:
        """Read-only normalized recipient name.

        >>> Parcel('PK-2', ' Nok ').owner
        'Nok'
        """
        return self._owner

    @property
    def collected(self) -> bool:
        """Whether the parcel has been collected.

        >>> p = Parcel('PK-2', 'Nok')
        >>> p.collected
        False
        >>> p.mark_collected()
        >>> p.collected
        True
        """
        return self._collected

    def mark_collected(self) -> None:
        """Change pending to collected; reject a second collection.

        >>> p = Parcel('PK-2', 'Nok')
        >>> p.mark_collected()
        >>> p.collected
        True
        >>> p.mark_collected()
        Traceback (most recent call last):
        ...
        ValueError: parcel already collected
        """
        if self._collected:
            raise ValueError("parcel already collected")
        self._collected = True

    def __str__(self) -> str:
        """Friendly display: '<id> | <owner> | pending/collected'.

        >>> p = Parcel('PK-2', 'Nok')
        >>> str(p)
        'PK-2 | Nok | pending'
        >>> p.mark_collected()
        >>> str(p)
        'PK-2 | Nok | collected'
        """
        status = "collected" if self._collected else "pending"
        return f"{self._tracking_id} | {self._owner} | {status}"
