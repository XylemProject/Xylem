"""Backend discovery and lookup (docs/backend-adapter-spec.md, section 3).

Every package under xylem/backends/ whose name does not start with "_" must
define a module-level BACKEND (a BackendAdapter instance). Adding a language
is dropping one such folder in; nothing else needs editing.

Rules:
- Import errors are loud. A backend that fails to import stops the CLI with
  its traceback; a silent skip would hide a whole language.
- Duplicate languages are an error.
- Overlapping extensions are an error. No backend's extension may end with
  another backend's (".c" vs a future ".cc" is fine; ".ts" vs ".d.ts" is
  not), so lookup never depends on scan order.
- A backend whose toolchain is missing is still registered. Availability is
  asked lazily through find_toolchain() / available().
"""
import importlib
import pkgutil
from typing import List, Optional

from .base import BackendAdapter, BackendError


class BackendRegistry:
    def __init__(self, backends: List[BackendAdapter]):
        self._backends = sorted(backends, key=lambda b: (b.order, b.language))
        self._by_language = {}
        self._by_extension = {}
        for backend in self._backends:
            if not isinstance(backend, BackendAdapter):
                raise BackendError(f"{backend!r} is not a BackendAdapter")
            if not backend.language:
                raise BackendError(f"{type(backend).__name__} has no language")
            key = backend.language.lower()
            if key in self._by_language:
                raise BackendError(f"duplicate backend language {backend.language}")
            self._by_language[key] = backend
            for ext in backend.source_extensions:
                if not ext.startswith("."):
                    raise BackendError(f"{backend.language} extension {ext!r} must start with '.'")
                self._by_extension.setdefault(ext.lower(), backend)
        self._check_overlaps()

    def _check_overlaps(self):
        owned = []
        for backend in self._backends:
            exts = set(e.lower() for e in backend.source_extensions)
            exts |= set(e.lower() for e in backend.dispatch_extensions())
            owned.extend((ext, backend) for ext in exts)
        for ext_a, backend_a in owned:
            for ext_b, backend_b in owned:
                if backend_a is backend_b:
                    continue
                if ext_a.endswith(ext_b):
                    raise BackendError(
                        f"extension {ext_a} ({backend_a.language}) overlaps {ext_b} ({backend_b.language})"
                    )

    @classmethod
    def discover(cls) -> "BackendRegistry":
        from .. import backends as package
        found = []
        for info in pkgutil.iter_modules(package.__path__):
            if not info.ispkg or info.name.startswith("_"):
                continue
            module = importlib.import_module(f"{package.__name__}.{info.name}")
            backend = getattr(module, "BACKEND", None)
            if backend is None:
                raise BackendError(f"xylem/backends/{info.name} has no BACKEND")
            found.append(backend)
        return cls(found)

    def all(self) -> List[BackendAdapter]:
        return list(self._backends)

    def for_extension(self, extension: str) -> Optional[BackendAdapter]:
        """Exact extension lookup, case-insensitive: ".py", ".C", ".kts"."""
        if not extension:
            return None
        return self._by_extension.get(extension.lower())

    def for_language(self, name: str) -> Optional[BackendAdapter]:
        return self._by_language.get((name or "").lower())

    def for_path(self, path: str) -> Optional[BackendAdapter]:
        """Suffix lookup, case-insensitive, over every extension a language owns.
        Same matching `languages` / `report` / `verify-examples` have always used."""
        lower = (path or "").lower()
        for backend in self._backends:
            if any(lower.endswith(ext.lower()) for ext in backend.source_extensions):
                return backend
        return None

    def for_hash_dir(self, name: str) -> Optional[BackendAdapter]:
        """The backend hash-dir sends a file to, or None ("skipped: not a backend file").

        Case-sensitive suffix match over dispatch_extensions(), exactly like the
        old `name.endswith(...)` chain. C dispatches only ".c" here (".h" files
        were never hashed), even though it owns ".h" for `languages`.
        """
        for backend in self._backends:
            if name.endswith(backend.dispatch_extensions()):
                return backend
        return None

    def available(self, backend: BackendAdapter) -> bool:
        """True when the backend is implemented and its toolchain probe succeeds."""
        return bool(backend.implemented and backend.find_toolchain())


REGISTRY = BackendRegistry.discover()


def get_backend(extension: str) -> Optional[BackendAdapter]:
    """Backend for an extension like ".py" (case-insensitive), or None."""
    return REGISTRY.for_extension(extension)


def get_backend_for_language(name: str) -> Optional[BackendAdapter]:
    return REGISTRY.for_language(name)


def backend_for_path(path: str) -> Optional[BackendAdapter]:
    return REGISTRY.for_path(path)


def hash_dir_backend(name: str) -> Optional[BackendAdapter]:
    return REGISTRY.for_hash_dir(name)


def list_backends() -> List[BackendAdapter]:
    """Every registered backend, available or not, in listing order."""
    return REGISTRY.all()
