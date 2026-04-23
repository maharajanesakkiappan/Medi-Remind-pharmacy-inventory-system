const API_BASE_URL = window.location.origin;

async function fetchAPI(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'API Request Failed');
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        // showToast(error.message, 'error'); // TODO: Implement toast
        return null;
    }
}
