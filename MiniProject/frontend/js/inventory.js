document.addEventListener('DOMContentLoaded', () => {
    loadInventory();
    loadMedicineOptions();
    loadSupplierOptions();
    setupForms();
});

async function loadInventory() {
    const tableBody = document.getElementById('inventory-table-body');
    const inventory = await fetchAPI('/inventory');

    tableBody.innerHTML = '';

    if (!inventory || inventory.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="6" class="px-6 py-8 text-center text-slate-400 text-sm">No inventory found. Add your first batch!</td></tr>`;
        return;
    }

    // We need medicine details for names, so let's fetch medicines too or handle joined data
    // The API /inventory returns med_id, so ideally we should fetch all medicines to map names OR update backend to return names.
    // For simplicity, let's assume valid med_ids and just show ID or fetch medicines map.
    // Let's create a map for efficiency.
    const medicines = await fetchAPI('/medicines');
    const medicineMap = new Map((medicines || []).map(m => [m.med_id, m]));

    inventory.forEach(item => {
        const med = medicineMap.get(item.med_id);
        const medName = med ? `${med.brand_name} (${med.generic_name})` : `Med #${item.med_id}`;

        // Status Badge Logic
        let statusBadge = '';
        if (item.expiry_status === 'Red') {
            statusBadge = `<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800">Expired</span>`;
        } else if (item.expiry_status === 'Yellow') {
            statusBadge = `<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">Expiring Soon</span>`;
        } else {
            statusBadge = `<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">Safe</span>`;
        }

        const tr = document.createElement('tr');
        tr.className = 'hover:bg-slate-50 transition-colors';
        tr.innerHTML = `
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-slate-900">#${item.batch_id}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-slate-600">${medName}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-slate-600">${item.quantity}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-slate-600">${item.expiry_date}</td>
            <td class="px-6 py-4 whitespace-nowrap">${statusBadge}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-slate-500">
                <button class="text-teal-600 hover:text-teal-900 font-medium" onclick="checkSuggestions(${item.batch_id})">Suggestions</button>
            </td>
        `;
        tableBody.appendChild(tr);
    });
}

// Modal Helpers
window.openAddMedicineModal = () => document.getElementById('medicine-modal').classList.replace('hidden', 'flex');
window.openAddBatchModal = () => document.getElementById('batch-modal').classList.replace('hidden', 'flex');
window.closeModal = (id) => document.getElementById(id).classList.replace('flex', 'hidden');

// Form Logic
function setupForms() {
    // Add Medicine
    document.getElementById('add-medicine-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        const data = Object.fromEntries(formData.entries());

        const result = await fetchAPI('/medicines/', {
            method: 'POST',
            body: JSON.stringify(data)
        });

        if (result) {
            closeModal('medicine-modal');
            e.target.reset();
            loadMedicineOptions(); // Refresh dropdown
            // toast('Medicine Added!');
        }
    });

    // Add Batch
    document.getElementById('add-batch-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        const data = Object.fromEntries(formData.entries());

        const result = await fetchAPI('/inventory/', {
            method: 'POST',
            body: JSON.stringify(data)
        });

        if (result) {
            closeModal('batch-modal');
            e.target.reset();
            loadInventory(); // Refresh table
            // toast('Batch Added!');
        }
    });
}

// Data Loaders for Selects
async function loadMedicineOptions() {
    const medicines = await fetchAPI('/medicines');
    const select = document.getElementById('batch-medicine-select');
    select.innerHTML = '<option value="">Select Medicine</option>'; // Reset

    if (medicines) {
        medicines.forEach(m => {
            const option = document.createElement('option');
            option.value = m.med_id;
            option.textContent = `${m.brand_name}`;
            select.appendChild(option);
        });
    }
}

async function loadSupplierOptions() {
    const suppliers = await fetchAPI('/suppliers');
    const select = document.getElementById('batch-supplier-select');
    select.innerHTML = '<option value="">Select Supplier</option>'; // Reset

    if (suppliers) {
        suppliers.forEach(s => {
            const option = document.createElement('option');
            option.value = s.supplier_id;
            option.textContent = s.supplier_name;
            select.appendChild(option);
        });
    }
}

window.checkSuggestions = async (batchId) => {
    const suggestions = await fetchAPI(`/advanced/suggestions/${batchId}`);
    if (suggestions && suggestions.length > 0) {
        const msg = suggestions.map(s => `${s.action}: ${s.reason}`).join('\n');
        alert(`Suggestions for Batch #${batchId}:\n${msg}`);
    } else {
        alert("No specific suggestions for this batch.");
    }
}
