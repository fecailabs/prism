class PrismError(Exception):
    pass


class InvalidTargetError(PrismError):
    pass


class StoreError(PrismError):
    pass


class IpaError(PrismError):
    pass


class AnalysisError(PrismError):
    pass


class MissingDependencyError(PrismError):
    pass
