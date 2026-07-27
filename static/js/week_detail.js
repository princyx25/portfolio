document.addEventListener('DOMContentLoaded', function() {
  // Initialize reveal animations
  initReveal();

  // Initialize week4 filters only if elements exist
  if (document.getElementById('notebook-grid')) {
    initWeek4Filters();
  }
});

// Reveal animation observer
function initReveal() {
  const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.1
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('active');
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
}

// Week 4: Machine Learning filters and search
function initWeek4Filters() {
  const searchInput = document.getElementById('notebook-search');
  const categorySelect = document.getElementById('notebook-category');
  const sortSelect = document.getElementById('notebook-sort');
  const clearButton = document.getElementById('clear-notebook-filters');
  const grid = document.getElementById('notebook-grid');
  const resultCount = document.getElementById('notebook-result-count');
  const emptyState = document.getElementById('notebook-empty-state');
  const allCards = Array.from(grid.querySelectorAll('.notebook-card'));

  function filterAndSort() {
    const query = searchInput.value.toLowerCase().trim();
    const category = categorySelect.value;
    const sort = sortSelect.value;

    // Filter
    let filteredCards = allCards.filter(card => {
      const name = card.dataset.name?.toLowerCase() || '';
      const cat = card.dataset.category?.toLowerCase() || '';
      const matchesQuery = name.includes(query);
      const matchesCategory = category === 'all' || cat === category;
      return matchesQuery && matchesCategory;
    });

    // Sort
    if (sort === 'az') {
      filteredCards.sort((a, b) => (a.dataset.name || '').localeCompare(b.dataset.name || ''));
    } else if (sort === 'za') {
      filteredCards.sort((a, b) => (b.dataset.name || '').localeCompare(a.dataset.name || ''));
    }

    // Update UI
    allCards.forEach(card => card.classList.add('is-hidden'));
    filteredCards.forEach(card => card.classList.remove('is-hidden'));

    // Show/hide empty state
    if (filteredCards.length === 0) {
      grid.classList.add('is-hidden');
      emptyState.classList.remove('is-hidden');
    } else {
      grid.classList.remove('is-hidden');
      emptyState.classList.add('is-hidden');
    }

    // Update result count
    const suffix = filteredCards.length !== 1 ? 's' : '';
    resultCount.textContent = `Showing ${filteredCards.length} algorithm${suffix}`;

    // Reorder in DOM
    filteredCards.forEach(card => grid.appendChild(card));
  }

  function clearFilters() {
    searchInput.value = '';
    categorySelect.value = 'all';
    sortSelect.value = 'az';
    filterAndSort();
  }

  // Event listeners
  searchInput.addEventListener('input', filterAndSort);
  categorySelect.addEventListener('change', filterAndSort);
  sortSelect.addEventListener('change', filterAndSort);
  clearButton.addEventListener('click', clearFilters);
}
