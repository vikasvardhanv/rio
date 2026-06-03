from pathlib import Path

from . import deprecations, icon_registry

__all__ = ["register_icon_set", "register_icon"]


@deprecations.deprecated(
    since="0.9.2",
    replacement="rio.Icon.register_icon_set",
)
def register_icon_set(
    set_name: str,
    set_archive_path: Path,
) -> None:
    """
    Add an icon set to the global registry. This allows the icons to be accessed
    as `"icon_set/icon_name"` or `"icon_set/icon_name:variant"`.

    There must not already be a set with the given name.

    ## Parameters

    `set_name`: The name of the icon set. This will be used to access the icons.

    `set_archive_path`: The path to the `.tar.xz` archive containing the icon
        set.
    """
    icon_registry.register_icon_set(set_name, set_archive_path)


@deprecations.deprecated(
    since="0.9.2",
    replacement="rio.Icon.register_icon",
)
def register_icon(
    icon_source: Path,
    icon_set: str,
    icon_name: str,
    variant_name: str | None,
) -> None:
    """
    Add a single icon to the global registry. This allows the icon to be
    accessed as `"icon_set/icon_name"` or `"icon_set/icon_name:variant"`.

    ## Parameters

    `icon_source`: The path to the SVG file containing the icon.

    `icon_set`: The name of the icon set to add the icon to.

    `icon_name`: The name of the icon. This will be used to access the icon.

    `variant_name`: The name of the variant. This will be used to access the
        icon. If `None`, the icon will be accessible without a variant.
    """
    icon_registry.register_single_icon(
        icon_source,
        icon_set,
        icon_name,
        variant_name,
    )
