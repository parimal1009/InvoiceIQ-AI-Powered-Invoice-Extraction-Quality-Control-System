// Invoice QC Console - Frontend JavaScript

const API_BASE_URL = 'http://localhost:8000';
let selectedFiles = [];
let currentFilter = 'all';
let validationResults = null;

// Tab switching
function switchTab(tab) {
    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
    
    if (tab === 'pdf') {
        document.querySelector('.tab:first-child').classList.add('active');
        document.getElementById('pdf-tab').classList.add('active');
    } else {
        document.querySelector('.tab:last-child').classList.add('active');
        document.getElementById('json-tab').classList.add('active');
    }
}

// File upload handling
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const processPdfBtn = document.getElementById('processPdfBtn');

// Drag and drop
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    
    const files = Array.from(e.dataTransfer.files).filter(f => f.name.endsWith('.pdf'));
    addFiles(files);
});

// File input change
fileInput.addEventListener('change', (e) => {
    const files = Array.from(e.target.files);
    addFiles(files);
});

function addFiles(files) {
    selectedFiles = [...selectedFiles, ...files];
    updateFileList();
    processPdfBtn.disabled = selectedFiles.length === 0;
}

function updateFileList() {
    if (selectedFiles.length === 0) {
        fileList.innerHTML = '';
        return;
    }
    
    fileList.innerHTML = '<h4>Selected Files:</h4>';
    selectedFiles.forEach((file, index) => {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.innerHTML = `
            <span>📄 ${file.name} (${(file.size / 1024).toFixed(1)} KB)</span>
            <button class="remove-btn" onclick="removeFile(${index})">Remove</button>
        `;
        fileList.appendChild(fileItem);
    });
}

function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
    processPdfBtn.disabled = selectedFiles.length === 0;
}

// Process PDFs
async function processPDFs() {
    if (selectedFiles.length === 0) {
        showError('Please select at least one PDF file');
        return;
    }
    
    showLoading(true);
    hideError();
    hideSummary();
    
    try {
        const formData = new FormData();
        selectedFiles.forEach(file => {
            formData.append('files', file);
        });
        
        const response = await fetch(`${API_BASE_URL}/extract-and-validate-pdfs`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Processing failed');
        }
        
        const data = await response.json();
        validationResults = data.validation;
        displayResults(validationResults);
        
    } catch (error) {
        showError(`Error: ${error.message}`);
    } finally {
        showLoading(false);
    }
}

// Process JSON
async function processJSON() {
    const jsonInput = document.getElementById('jsonInput').value.trim();
    
    if (!jsonInput) {
        showError('Please paste invoice JSON data');
        return;
    }
    
    showLoading(true);
    hideError();
    hideSummary();
    
    try {
        const invoices = JSON.parse(jsonInput);
        
        if (!Array.isArray(invoices)) {
            throw new Error('JSON must be an array of invoices');
        }
        
        const response = await fetch(`${API_BASE_URL}/validate-json`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(invoices)
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Validation failed');
        }
        
        validationResults = await response.json();
        displayResults(validationResults);
        
    } catch (error) {
        if (error instanceof SyntaxError) {
            showError('Invalid JSON format. Please check your input.');
        } else {
            showError(`Error: ${error.message}`);
        }
    } finally {
        showLoading(false);
    }
}

// Display results
function displayResults(results) {
    const summary = results.summary;
    
    // Update stats
    document.getElementById('totalCount').textContent = summary.total_invoices;
    document.getElementById('validCount').textContent = summary.valid_invoices;
    document.getElementById('invalidCount').textContent = summary.invalid_invoices;
    document.getElementById('successRate').textContent = summary.validation_rate;
    
    // Display invoices table
    displayInvoicesTable(results.results);
    
    // Show summary
    document.getElementById('summary').classList.add('show');
}

function displayInvoicesTable(invoices) {
    const tbody = document.getElementById('invoicesBody');
    tbody.innerHTML = '';
    
    const filteredInvoices = filterInvoicesByStatus(invoices);
    
    filteredInvoices.forEach(invoice => {
        const row = document.createElement('tr');
        row.className = invoice.is_valid ? 'valid-row' : 'invalid-row';
        
        const statusBadge = invoice.is_valid 
            ? '<span class="status-badge valid">✓ Valid</span>'
            : '<span class="status-badge invalid">✗ Invalid</span>';
        
        const errorsList = invoice.errors.length > 0
            ? `<ul class="error-list">${invoice.errors.map(e => `<li>${e}</li>`).join('')}</ul>`
            : '<span style="color: #28a745;">No errors</span>';
        
        row.innerHTML = `
            <td><strong>${invoice.invoice_id}</strong></td>
            <td>${invoice.source_file}</td>
            <td>${statusBadge}</td>
            <td>${errorsList}</td>
        `;
        
        tbody.appendChild(row);
    });
    
    if (filteredInvoices.length === 0) {
        tbody.innerHTML = '<tr><td colspan="4" style="text-align: center; padding: 40px; color: #999;">No invoices match the current filter</td></tr>';
    }
}

function filterInvoicesByStatus(invoices) {
    if (currentFilter === 'all') {
        return invoices;
    } else if (currentFilter === 'valid') {
        return invoices.filter(inv => inv.is_valid);
    } else if (currentFilter === 'invalid') {
        return invoices.filter(inv => !inv.is_valid);
    }
    return invoices;
}

function filterInvoices(filter) {
    currentFilter = filter;
    
    // Update active filter button
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Re-display table with filter
    if (validationResults) {
        displayInvoicesTable(validationResults.results);
    }
}

// UI helpers
function showLoading(show) {
    const loading = document.getElementById('loading');
    if (show) {
        loading.classList.add('show');
    } else {
        loading.classList.remove('show');
    }
}

function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    errorDiv.textContent = message;
    errorDiv.classList.add('show');
}

function hideError() {
    document.getElementById('errorMessage').classList.remove('show');
}

function hideSummary() {
    document.getElementById('summary').classList.remove('show');
}

// Check API health on load
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (!response.ok) {
            showError('Warning: API server may not be running. Please start the backend server.');
        }
    } catch (error) {
        showError('Warning: Cannot connect to API server. Please ensure the backend is running on http://localhost:8000');
    }
}

// Initialize
window.addEventListener('load', () => {
    checkAPIHealth();
});
