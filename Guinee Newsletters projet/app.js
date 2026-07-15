// On attend que la page soit complètement chargée
document.addEventListener('DOMContentLoaded', () => {
    
    // On récupère le formulaire d'inscription grâce à son ID
    const newsletterForm = document.getElementById('newsletterForm');

    // On écoute l'événement "submit" (la validation du formulaire)
    if (newsletterForm) {
        newsletterForm.addEventListener('submit', (event) => {
            // Empêche la page de se recharger par défaut
            event.preventDefault(); 
            
            // Récupère l'email saisi pour de futurs traitements
            const emailInput = newsletterForm.querySelector('input[type="email"]');
            const userEmail = emailInput ? emailInput.value : '';

            // Affiche l'alerte de remerciement
            alert('Merci pour votre inscription !');
            
            // Optionnel : Tu peux vider le champ après validation
            newsletterForm.reset();
        });
    }
    
});
