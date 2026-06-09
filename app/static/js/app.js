const form = document.getElementById("recommendation-form");
const resultCard = document.getElementById("result-card");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const payload = {
        usage: form.usage.value,
        budget: Number(form.budget.value),
        mobility: form.mobility.checked,
        multitasking: form.multitasking.checked,
        workload: form.workload.value,
        upgrade_horizon: form.upgrade_horizon.value,
        performance_focus: form.performance_focus.value,
        game_focus: form.game_focus.value,
        software_stack: form.software_stack.value.trim(),
        file_profile: form.file_profile.value.trim(),
        battery_priority: form.battery_priority.checked,
        upgrade_interest: form.upgrade_interest.checked,
    };

    setLoadingState();

    try {
        const response = await fetch("/api/recommendation", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload),
        });

        if (!response.ok) {
            throw new Error("Nao foi possivel gerar a recomendacao.");
        }

        const recommendation = await response.json();
        renderRecommendation(recommendation);
    } catch (error) {
        renderError(error.message);
    }
});

function setLoadingState() {
    resultCard.className = "result-card";
    resultCard.innerHTML = "<p class='result-placeholder'>Comparando suas respostas com as regras de CPU, memoria, GPU, mobilidade e longevidade...</p>";
}

function renderRecommendation(recommendation) {
    const highlights = recommendation.highlights.length
        ? recommendation.highlights.map((item) => `<li>${item}</li>`).join("")
        : "<li>Sem destaques adicionais.</li>";

    const warnings = recommendation.warnings.length
        ? recommendation.warnings.map((item) => `<li>${item}</li>`).join("")
        : "<li>Nenhum alerta relevante para o perfil informado.</li>";

    resultCard.className = "result-card";
    resultCard.innerHTML = `
        <div class="result-heading">
            <div>
                <p class="result-kicker">${recommendation.recommendation_tier}</p>
                <h2 class="result-headline">${recommendation.equipment_type}</h2>
            </div>
            <p class="result-profile">${recommendation.target_profile}</p>
        </div>

        <div class="result-grid">
            <div class="result-item">
                <strong>Processador</strong>
                <span>${recommendation.cpu}</span>
            </div>
            <div class="result-item">
                <strong>Memoria</strong>
                <span>${recommendation.ram}</span>
            </div>
            <div class="result-item">
                <strong>Armazenamento</strong>
                <span>${recommendation.storage}</span>
            </div>
            <div class="result-item">
                <strong>GPU</strong>
                <span>${recommendation.gpu}</span>
            </div>
        </div>

        <div class="result-summary">
            <strong>Diagnostico</strong>
            <p>${recommendation.summary}</p>
        </div>

        <div class="analysis-grid">
            <section class="analysis-block">
                <strong>Destaques da recomendacao</strong>
                <ul>${highlights}</ul>
            </section>
            <section class="analysis-block analysis-block--warning">
                <strong>Pontos de atencao</strong>
                <ul>${warnings}</ul>
            </section>
        </div>
    `;
}

function renderError(message) {
    resultCard.className = "result-card";
    resultCard.innerHTML = `<p class="error-message">${message}</p>`;
}
