// Configuration de l'API
// En production (Vercel): utiliser la variable d'environnement
// Sinon utiliser localhost pour dev local
const API_BASE_URL = window.location.hostname === 'localhost' 
    ? 'http://localhost:5001'
    : 'https://mon-api-railway.up.railway.app'; // À remplacer par votre URL Railway

console.log('API URL:', API_BASE_URL);

const usernameInput = document.getElementById('usernameInput');
const searchBtn = document.getElementById('searchBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const resultsSection = document.getElementById('resultsSection');
const resultUsername = document.getElementById('resultUsername');
const resultSummary = document.getElementById('resultSummary');
const resultStats = document.getElementById('resultStats');

// Rechercher au clic du bouton
searchBtn.addEventListener('click', searchUser);

// Rechercher au Enter
usernameInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        searchUser();
    }
});

async function searchUser() {
    const username = usernameInput.value.trim();

    if (!username) {
        showError('Veuillez entrer un username GitHub');
        return;
    }

    // Désactiver les contrôles
    searchBtn.disabled = true;
    usernameInput.disabled = true;

    // Afficher le spinner
    loadingSpinner.classList.remove('hidden');
    errorMessage.classList.add('hidden');
    resultsSection.classList.add('hidden');

    try {
        const response = await fetch(`${API_BASE_URL}/inspect/${encodeURIComponent(username)}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || `Erreur: ${response.status}`);
        }

        const data = await response.json();
        displayResults(data);
    } catch (error) {
        console.error('Error:', error);
        showError(`Erreur lors de la récupération des données: ${error.message}`);
    } finally {
        // Réactiver les contrôles
        loadingSpinner.classList.add('hidden');
        searchBtn.disabled = false;
        usernameInput.disabled = false;
    }
}

function displayResults(data) {
    resultUsername.textContent = `@${data.username}`;
    resultSummary.textContent = data.summary;

    // Afficher les statistiques formatées
    const stats = data.statistics;
    let statsHTML = `
        <h3>📊 Statistiques</h3>
        <div class="stat-row">
            <span class="stat-label">📦 Nombre de repositories:</span>
            <span class="stat-value">${stats.total_repos}</span>
        </div>
        <div class="stat-row">
            <span class="stat-label">🔧 Langage principal:</span>
            <span class="stat-value">${stats.main_language}</span>
        </div>
        <div class="stat-row">
            <span class="stat-label">📈 Distribution des langages:</span>
        </div>
    `;

    // Ajouter les langages
    if (Object.keys(stats.languages).length > 0) {
        statsHTML += '<div style="padding: 10px 0;">';
        for (const [lang, count] of Object.entries(stats.languages)) {
            statsHTML += `<span class="stat-item">${lang}: ${count}</span>`;
        }
        statsHTML += '</div>';
    }

    resultStats.innerHTML = statsHTML;
    resultsSection.classList.remove('hidden');

    // Focus sur les résultats
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
    resultsSection.classList.add('hidden');
}

function resetForm() {
    usernameInput.value = '';
    errorMessage.classList.add('hidden');
    resultsSection.classList.add('hidden');
    usernameInput.focus();
}
