from app.models.hardware import (
    GameFocus,
    PerformanceFocus,
    RecommendationRequest,
    RecommendationResponse,
    UpgradeHorizon,
    UsageProfile,
    WorkloadLevel,
)


def build_recommendation(data: RecommendationRequest) -> RecommendationResponse:
    recommendation = {
        "recommendation_tier": "Equilibrado",
        "equipment_type": "Desktop equilibrado",
        "cpu": "Intel Core i5 ou AMD Ryzen 5",
        "ram": "16 GB",
        "storage": "SSD NVMe de 512 GB",
        "gpu": "Graficos integrados ou GPU de entrada",
        "target_profile": "",
        "summary": "",
        "highlights": [],
        "warnings": [],
    }

    if data.mobility:
        recommendation["equipment_type"] = "Notebook equilibrado"
    else:
        recommendation["equipment_type"] = "Desktop equilibrado"

    if data.usage == UsageProfile.BASIC:
        _apply_basic_rules(recommendation, data)
    else:
        if data.usage == UsageProfile.WORK:
            _apply_work_rules(recommendation, data)
        else:
            if data.usage == UsageProfile.GAMING:
                _apply_gaming_rules(recommendation, data)
            else:
                _apply_creative_rules(recommendation, data)

    _apply_workload_rules(recommendation, data)
    _apply_focus_rules(recommendation, data)
    _apply_storage_rules(recommendation, data)
    _apply_longevity_rules(recommendation, data)
    _apply_budget_rules(recommendation, data)
    _build_summary(recommendation, data)

    return RecommendationResponse(**recommendation)


def _apply_basic_rules(recommendation: dict, data: RecommendationRequest) -> None:
    recommendation["recommendation_tier"] = "Essencial"
    recommendation["target_profile"] = "Uso academico, navegador, office, streaming e rotina leve."

    if data.mobility:
        recommendation["equipment_type"] = "Notebook essencial"
    else:
        recommendation["equipment_type"] = "Desktop essencial"

    if data.multitasking or data.workload != WorkloadLevel.LIGHT:
        recommendation["cpu"] = "Intel Core i5 ou AMD Ryzen 5"
        recommendation["ram"] = "16 GB"
        recommendation["highlights"].append("A multitarefa pede folga maior de memoria e um processador de linha media.")
    else:
        recommendation["cpu"] = "Intel Core i3 ou AMD Ryzen 3"
        recommendation["ram"] = "8 GB"

    recommendation["storage"] = "SSD NVMe de 256 GB"
    recommendation["gpu"] = "Graficos integrados"


def _apply_work_rules(recommendation: dict, data: RecommendationRequest) -> None:
    recommendation["recommendation_tier"] = "Produtivo"
    recommendation["target_profile"] = "Programacao, escritorio, browser com muitas abas, banco de dados e ferramentas de trabalho."

    if data.mobility:
        recommendation["equipment_type"] = "Notebook profissional"
    else:
        recommendation["equipment_type"] = "Desktop profissional"

    recommendation["cpu"] = "Intel Core i5 ou AMD Ryzen 5"
    recommendation["ram"] = "16 GB" if data.multitasking else "8 GB"
    recommendation["storage"] = "SSD NVMe de 512 GB"
    recommendation["gpu"] = "Graficos integrados ou GPU de entrada"

    if "docker" in data.software_stack.lower() or "vm" in data.software_stack.lower():
        recommendation["cpu"] = "Intel Core i7 ou AMD Ryzen 7"
        recommendation["ram"] = "32 GB"
        recommendation["highlights"].append("Ferramentas de virtualizacao elevam bastante a demanda de CPU e memoria.")


def _apply_gaming_rules(recommendation: dict, data: RecommendationRequest) -> None:
    recommendation["recommendation_tier"] = "Gamer"
    recommendation["target_profile"] = "Jogos competitivos, AAA, streaming casual e busca por estabilidade grafica."

    if data.mobility:
        recommendation["equipment_type"] = "Notebook gamer"
    else:
        recommendation["equipment_type"] = "Desktop gamer"

    recommendation["cpu"] = "Intel Core i7 ou AMD Ryzen 7"
    recommendation["ram"] = "16 GB"
    recommendation["storage"] = "SSD NVMe de 1 TB"
    recommendation["gpu"] = "Placa dedicada intermediaria"

    if data.game_focus == GameFocus.ESPORTS:
        recommendation["gpu"] = "Placa dedicada de entrada ou intermediaria"
        recommendation["highlights"].append("Jogos competitivos priorizam taxa de quadros e boa CPU antes de GPU extrema.")
    else:
        if data.game_focus == GameFocus.AAA:
            recommendation["gpu"] = "Placa dedicada forte"
            recommendation["ram"] = "32 GB" if data.workload == WorkloadLevel.INTENSE else recommendation["ram"]
            recommendation["highlights"].append("Titulos AAA recentes pedem GPU mais forte e mais folga de memoria.")


def _apply_creative_rules(recommendation: dict, data: RecommendationRequest) -> None:
    recommendation["recommendation_tier"] = "Workstation"
    recommendation["target_profile"] = "Edicao de video, renderizacao, modelagem 3D, motion e projetos pesados."

    if data.mobility:
        recommendation["equipment_type"] = "Notebook workstation"
    else:
        recommendation["equipment_type"] = "Desktop workstation"

    recommendation["cpu"] = "Intel Core i7/i9 ou AMD Ryzen 7/9"
    recommendation["ram"] = "32 GB"
    recommendation["storage"] = "SSD NVMe de 1 TB"
    recommendation["gpu"] = "Placa dedicada de alto desempenho"

    if "after effects" in data.software_stack.lower() or "blender" in data.software_stack.lower():
        recommendation["highlights"].append("Seu conjunto de software favorece CPU forte, bastante RAM e GPU dedicada consistente.")


def _apply_workload_rules(recommendation: dict, data: RecommendationRequest) -> None:
    if data.workload == WorkloadLevel.LIGHT:
        recommendation["highlights"].append("Carga de trabalho leve permite evitar exageros e focar em equilibrio.")
    else:
        if data.workload == WorkloadLevel.MODERATE:
            recommendation["highlights"].append("Carga moderada pede configuracao com boa folga para manter fluidez.")
        else:
            recommendation["recommendation_tier"] = "Alto desempenho"
            recommendation["highlights"].append("Carga intensa justifica priorizar CPU, RAM e refrigeração mais robustas.")
            recommendation["cpu"] = _upgrade_cpu(recommendation["cpu"])
            recommendation["ram"] = _upgrade_ram(recommendation["ram"])


def _apply_focus_rules(recommendation: dict, data: RecommendationRequest) -> None:
    if data.performance_focus == PerformanceFocus.PERFORMANCE:
        recommendation["highlights"].append("Voce priorizou desempenho bruto acima de portabilidade ou silencio.")
        recommendation["cpu"] = _upgrade_cpu(recommendation["cpu"])
        recommendation["ram"] = _upgrade_ram(recommendation["ram"])

        if "integrados" in recommendation["gpu"].lower() or "entrada" in recommendation["gpu"].lower():
            recommendation["gpu"] = "Placa dedicada intermediaria"

    else:
        if data.performance_focus == PerformanceFocus.MOBILITY:
            if not data.mobility:
                recommendation["warnings"].append("Voce priorizou mobilidade, mas marcou que nao precisa transportar a maquina com frequencia.")
            recommendation["highlights"].append("A decisao deve favorecer notebook com bom peso, autonomia e aquecimento controlado.")
        else:
            if data.performance_focus == PerformanceFocus.QUIET:
                recommendation["highlights"].append("Prioridade por silencio indica evitar configuracoes extremas sem necessidade real.")
                if data.usage == UsageProfile.GAMING or data.usage == UsageProfile.CREATIVE:
                    recommendation["warnings"].append("Silencio e alto desempenho grafico costumam elevar custo ou exigir concessoes.")
            else:
                recommendation["highlights"].append("Perfil equilibrado entre desempenho, custo e praticidade.")

    if data.battery_priority:
        if data.mobility:
            recommendation["highlights"].append("Autonomia alta reforca a escolha por notebook com processador eficiente.")
        else:
            recommendation["warnings"].append("Prioridade por bateria so faz sentido real em um equipamento portatil.")


def _apply_storage_rules(recommendation: dict, data: RecommendationRequest) -> None:
    file_profile = data.file_profile.lower()

    if "4k" in file_profile or "grande" in file_profile or "biblioteca" in file_profile or "muitos arquivos" in file_profile:
        recommendation["storage"] = "SSD NVMe de 1 TB com margem para expansao"
        recommendation["highlights"].append("Seu volume de arquivos pede armazenamento mais folgado desde o inicio.")
    else:
        if "medio" in file_profile or "projetos" in file_profile:
            recommendation["storage"] = _ensure_storage(recommendation["storage"], "SSD NVMe de 1 TB")


def _apply_longevity_rules(recommendation: dict, data: RecommendationRequest) -> None:
    if data.upgrade_horizon == UpgradeHorizon.LONG:
        recommendation["highlights"].append("Horizonte longo exige evitar configuracoes no limite minimo do perfil.")
        recommendation["ram"] = _upgrade_ram(recommendation["ram"])

        if data.upgrade_interest:
            if data.mobility:
                recommendation["warnings"].append("Notebook oferece menos margem de upgrade do que desktop em CPU, GPU e refrigeração.")
            else:
                recommendation["highlights"].append("Desktop e a melhor base para upgrades graduais no seu horizonte de uso.")
    else:
        if data.upgrade_horizon == UpgradeHorizon.SHORT:
            recommendation["highlights"].append("Horizonte curto permite uma compra mais racional sem superdimensionar a maquina.")


def _apply_budget_rules(recommendation: dict, data: RecommendationRequest) -> None:
    if data.budget <= 3000:
        recommendation["warnings"].append("Orcamento de entrada: sera preciso priorizar o que realmente impacta sua rotina.")
        if data.usage == UsageProfile.GAMING or data.usage == UsageProfile.CREATIVE:
            recommendation["warnings"].append("Para jogos modernos ou criacao pesada, esse orcamento tende a ficar abaixo do ideal.")
    else:
        if data.budget <= 6000:
            recommendation["highlights"].append("Seu orcamento ja permite montar uma configuracao bem equilibrada.")
        else:
            recommendation["highlights"].append("Seu orcamento permite mirar em maior longevidade e menos concessoes.")


def _build_summary(recommendation: dict, data: RecommendationRequest) -> None:
    recommendation["summary"] = (
        f"Analisei um perfil {data.usage.value}, com carga {data.workload.value}, foco {data.performance_focus.value} "
        f"e horizonte de upgrade {data.upgrade_horizon.value}. "
        f"A recomendacao favorece {recommendation['equipment_type'].lower()} porque ela atende melhor ao contexto descrito em "
        f"'{data.software_stack}' e ao volume de trabalho informado em '{data.file_profile}'."
    )


def _upgrade_cpu(cpu: str) -> str:
    if "i3" in cpu.lower() or "ryzen 3" in cpu.lower():
        return "Intel Core i5 ou AMD Ryzen 5"
    if "i5" in cpu.lower() or "ryzen 5" in cpu.lower():
        return "Intel Core i7 ou AMD Ryzen 7"
    return cpu


def _upgrade_ram(ram: str) -> str:
    if ram == "8 GB":
        return "16 GB"
    if ram == "16 GB":
        return "32 GB"
    return ram


def _ensure_storage(current_storage: str, desired_storage: str) -> str:
    if current_storage == "SSD NVMe de 256 GB":
        return desired_storage
    if current_storage == "SSD NVMe de 512 GB":
        return desired_storage
    return current_storage
