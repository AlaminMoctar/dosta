// script.js

document.addEventListener('DOMContentLoaded', () => {
    const sliderWrapper = document.querySelector('.slider-wrapper');
    const slides = document.querySelectorAll('.slide');
    const prevButton = document.querySelector('.nav-button.prev');
    const nextButton = document.querySelector('.nav-button.next');
    const dotsContainer = document.querySelector('.slider-dots');
    const dots = document.querySelectorAll('.dot');

    let currentIndex = 0;
    const slideWidth = slides[0].clientWidth; // Largeur d'une diapositive

    // Fonction pour mettre à jour la position du slider
    function updateSliderPosition() {
        sliderWrapper.style.transform = `translateX(${-currentIndex * slideWidth}px)`;
        updateDots();
    }

    // Fonction pour mettre à jour les points actifs
    function updateDots() {
        dots.forEach((dot, index) => {
            if (index === currentIndex) {
                dot.classList.add('active');
            } else {
                dot.classList.remove('active');
            }
        });
    }

    // Gérer le clic sur le bouton "Suivant"
    nextButton.addEventListener('click', () => {
        currentIndex = (currentIndex + 1) % slides.length;
        updateSliderPosition();
    });

    // Gérer le clic sur le bouton "Précédent"
    prevButton.addEventListener('click', () => {
        currentIndex = (currentIndex - 1 + slides.length) % slides.length;
        updateSliderPosition();
    });

    // Gérer le clic sur les points de navigation
    dots.forEach((dot, index) => {
        dot.addEventListener('click', () => {
            currentIndex = index;
            updateSliderPosition();
        });
    });

    // Initialisation : s'assurer que le premier point est actif
    updateDots();

    // Optionnel: Redimensionnement du slider si la fenêtre change de taille
    window.addEventListener('resize', () => {
        // Recalculer la largeur de la diapositive en cas de redimensionnement
        // C'est important pour la responsivité
        const newSlideWidth = slides[0].clientWidth;
        // Si la largeur a changé, mettez à jour la transformation
        if (newSlideWidth !== slideWidth) {
             updateSliderPosition();
        }
    });

    // Optionnel: Défilement automatique
    setInterval(() => {
        currentIndex = (currentIndex + 1) % slides.length;
        updateSliderPosition();
     }, 3000); // Change de diapositive toutes les 5 secondes
});