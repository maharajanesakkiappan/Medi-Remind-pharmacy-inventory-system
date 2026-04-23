document.addEventListener('DOMContentLoaded', () => {
    loadDashboardStats();
    loadSuggestions(); // Load initial suggestions
});

async function loadDashboardStats() {
    const stats = await fetchAPI('/dashboard/stats');
    if (!stats) return;

    // Update Cards
    document.getElementById('stat-total').textContent = stats.total_medicines;
    document.getElementById('stat-expired').textContent = stats.expired_stock;
    document.getElementById('stat-warning').textContent = stats.expiring_soon;
    document.getElementById('stat-safe').textContent = stats.safe_medicines;

    // Render Chart
    renderExpiryChart(stats);
}

function renderExpiryChart(stats) {
    const ctx = document.getElementById('expiryChart').getContext('2d');

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Expired', 'Expiring Soon', 'Safe'],
            datasets: [{
                data: [stats.expired_stock, stats.expiring_soon, stats.safe_medicines],
                backgroundColor: [
                    '#DC2626', // Red-600
                    '#CA8A04', // Yellow-600
                    '#16A34A'  // Green-600
                ],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'right',
                    labels: {
                        usePointStyle: true,
                        font: { family: 'Inter', size: 12 }
                    }
                }
            },
            cutout: '75%'
        }
    });
}

// Mocking suggestions loading for now, as we need actual expiring batches to get real API suggestions
// In a real flow, we would fetch expiring batches first, then get suggestions for them.
async function loadSuggestions() {
    const container = document.getElementById('suggestions-container');

    // For demo purposes, if we have Expiring Soon stock (YELLOW), we warn the user.
    // Ideally we would fetch `/inventory` filter by status and then call `/advanced/suggestions/{id}`

    // Quick Fetch of all inventory to find expiring items
    const inventory = await fetchAPI('/inventory');
    if (!inventory) {
        container.innerHTML = '<p class="text-slate-500 text-sm">Unavailable.</p>';
        return;
    }

    const expiringItems = inventory.filter(item => item.expiry_status === 'Yellow' || item.expiry_status === 'Red');

    container.innerHTML = ''; // Clear loading

    if (expiringItems.length === 0) {
        container.innerHTML = `
            <div class="text-center py-8">
                <div class="inline-flex p-3 bg-green-50 rounded-full text-green-500 mb-2">
                    <i data-lucide="check"></i>
                </div>
                <p class="text-slate-500 text-sm">All stock is safe!</p>
            </div>
        `;
        lucide.createIcons();
        return;
    }

    // Process first 5 expiring items for suggestions
    for (const item of expiringItems.slice(0, 5)) {
        // Fetch specific suggestion for this batch
        const suggestions = await fetchAPI(`/advanced/suggestions/${item.batch_id}`);

        if (suggestions && suggestions.length > 0) {
            const suggestion = suggestions[0]; // Take top priority suggestion
            console.log('Suggestion:', suggestion); // DEBUG: Log suggestion data

            const card = document.createElement('div');
            card.className = 'bg-white border border-slate-100 rounded-lg p-4 shadow-sm hover:shadow-md transition-shadow cursor-pointer';
            card.innerHTML = `
                <div class="flex justify-between items-start mb-2">
                    <span class="text-xs font-bold px-2 py-1 rounded bg-indigo-50 text-indigo-600">Batch #${item.batch_id}</span>
                    <span class="text-xs font-medium text-slate-400">Expires: ${item.expiry_date}</span>
                </div>
                <h4 class="font-medium text-slate-800 text-sm mb-1">${suggestion.action}</h4>
                <p class="text-xs text-slate-500 mb-2">${suggestion.reason}</p>
                ${suggestion.supplier_name ? `
                    <div class="mt-3 pt-3 border-t border-slate-100">
                        <div class="flex justify-between items-center mb-2">
                             <div>
                                <p class="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Supplier</p>
                                <p class="text-sm font-semibold text-slate-700">${suggestion.supplier_name}</p>
                             </div>
                             ${suggestion.contact_info ? `
                                <a href="tel:${suggestion.contact_info}" class="flex items-center gap-1.5 px-3 py-1.5 bg-indigo-50 hover:bg-indigo-100 text-indigo-600 rounded-md transition-colors text-xs font-medium">
                                    <i data-lucide="phone" class="w-3 h-3"></i> Call Seller
                                </a>
                             ` : ''}
                        </div>
                        ${suggestion.contact_info ? `
                            <div class="flex items-center gap-2 text-xs text-slate-500">
                                <i data-lucide="phone" class="w-3 h-3 text-slate-400"></i>
                                <span>${suggestion.contact_info}</span>
                            </div>
                        ` : ''}
                    </div>
                ` : ''}
            `;
            container.appendChild(card);
        }
    }
}
