document.addEventListener('DOMContentLoaded', () => {
    // 1. Cible le bouton par son ID
    const addProductBtn = document.getElementById('addProductBtn');
    
    // Assumons que vous avez un formulaire modale avec cet ID
    const productFormModal = document.getElementById('productFormModal');

    // 2. Attache un écouteur d'événement (event listener) pour le clic
    addProductBtn.addEventListener('click', () => {
        // 3. Définis l'action (ici, afficher le formulaire)
        
        // Méthode simple : affiche le formulaire en changeant son style
        if (productFormModal) {
            productFormModal.style.display = 'block';
            console.log('Bouton "Add Product" cliqué. Le formulaire est maintenant visible.');
        } else {
            console.error('Erreur: Le conteneur du formulaire modale (productFormModal) est introuvable.');
        }

        // Si vous travaillez avec des classes CSS (recommandé) :
        // productFormModal.classList.add('is-visible'); 
    });
    
    // Optionnel : Gérer la fermeture du formulaire (ex: en cliquant sur un bouton "Fermer")
    // const closeBtn = document.getElementById('closeModalBtn');
    // if (closeBtn) {
    //     closeBtn.addEventListener('click', () => {
    //         productFormModal.style.display = 'none';
    //     });
    // }
});