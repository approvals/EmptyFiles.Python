# EmptyFiles.Python

Serves empty files of many types (images, documents, archives, ...), so tools like ApprovalTests can create a valid "empty" file for any extension.

- Published to PyPI as `empty-files`.
- Run tests with `python -m pytest` and type checks with `python -m mypy .`.
- To release, create a GitHub release with a `vX.Y.Z` tag. The "Upload Python Package" workflow sets `empty_files/version.py` from the tag and publishes to PyPI.
