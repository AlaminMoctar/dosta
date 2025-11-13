
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const searchResultsContainer = document.getElementById('searchResults');
    
    // Sample data (replace with your actual data source)
    const data = [
        "Apple",
        "Banana",
        "Orange",
        "Grapes",
        "Pineapple",
        "Strawberry",
        "Blueberry",
        "Raspberry",
        "Watermelon"
    ];
    
    searchInput.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase();
        const filteredResults = data.filter(item =>
            item.toLowerCase().includes(searchTerm) && searchTerm.length > 0
        );
    
        displayResults(filteredResults);
        searchResultsContainer.classList.toggle('active', filteredResults.length > 0 && searchTerm.length > 0);
    });
    
    function displayResults(results) {
        searchResultsContainer.innerHTML = '';
        if (results.length === 0 && searchInput.value.trim() !== "") {
            const noResults = document.createElement('li');
            noResults.textContent = 'No results found.';
            searchResultsContainer.appendChild(noResults);
        } else {
            const ul = document.createElement('ul');
            results.forEach(result => {
                const li = document.createElement('li');
                li.textContent = result;
                li.addEventListener('click', function() {
                    searchInput.value = this.textContent;
                    searchResultsContainer.classList.remove('active');
                });
                ul.appendChild(li);
            });
            searchResultsContainer.appendChild(ul);
        }
    }
    
    // Close search results when clicking outside
    document.addEventListener('click', function(event) {
        if (!searchContainer.contains(event.target)) {
            searchResultsContainer.classList.remove('active');
        }
    });
    
    const searchContainer = document.querySelector('.search-container');
    });