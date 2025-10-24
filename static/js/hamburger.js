// Seleciona hamburger e barra lateral
const hamburger = document.getElementById('hamburger');
const sidebar = document.getElementById('sidebar');

// Alterna a barra lateral e anima o hamburger
hamburger.addEventListener('click', () => {
    sidebar.classList.toggle('active');
    hamburger.classList.toggle('open');
});
