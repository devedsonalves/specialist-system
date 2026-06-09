from enum import Enum

from pydantic import BaseModel, Field


class UsageProfile(str, Enum):
    BASIC = "basic"
    WORK = "work"
    GAMING = "gaming"
    CREATIVE = "creative"


class WorkloadLevel(str, Enum):
    LIGHT = "light"
    MODERATE = "moderate"
    INTENSE = "intense"


class UpgradeHorizon(str, Enum):
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


class PerformanceFocus(str, Enum):
    BALANCED = "balanced"
    PERFORMANCE = "performance"
    MOBILITY = "mobility"
    QUIET = "quiet"


class GameFocus(str, Enum):
    NONE = "none"
    ESPORTS = "esports"
    AAA = "aaa"


class RecommendationRequest(BaseModel):
    usage: UsageProfile = Field(..., description="Perfil principal de uso do computador.")
    budget: int = Field(..., ge=1000, le=50000, description="Orcamento disponivel em reais.")
    mobility: bool = Field(..., description="Indica se o usuario precisa transportar a maquina.")
    multitasking: bool = Field(..., description="Indica se o usuario costuma usar varios programas em paralelo.")
    workload: WorkloadLevel = Field(..., description="Nivel medio de carga de trabalho esperado.")
    upgrade_horizon: UpgradeHorizon = Field(..., description="Tempo esperado antes de sentir necessidade de upgrade.")
    performance_focus: PerformanceFocus = Field(..., description="Prioridade central da compra.")
    game_focus: GameFocus = Field(..., description="Tipo de carga de jogos, quando aplicavel.")
    software_stack: str = Field(..., min_length=3, max_length=300, description="Softwares, jogos ou ferramentas principais.")
    file_profile: str = Field(..., min_length=3, max_length=200, description="Volume de arquivos e projetos manipulados.")
    battery_priority: bool = Field(..., description="Se autonomia de bateria e importante.")
    upgrade_interest: bool = Field(..., description="Se o usuario quer margem clara para upgrades futuros.")


class RecommendationResponse(BaseModel):
    recommendation_tier: str
    equipment_type: str
    cpu: str
    ram: str
    storage: str
    gpu: str
    target_profile: str
    summary: str
    highlights: list[str]
    warnings: list[str]
