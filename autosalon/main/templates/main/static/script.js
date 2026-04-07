
console.log("Saytga xush kelibsiz!");

// Masalan, barcha kartalarga bosganda ogohlantirish
document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('click', () => {
            console.log("Karta bosildi");
        });
    });
});