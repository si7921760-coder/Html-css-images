// --- SK TOWER INTERACTIVITY ---

document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Mobile Menu Toggle
    const nav = document.querySelector('.nav-links');
    const burger = document.createElement('div');
    burger.innerHTML = '<i class="fas fa-bars"></i>';
    burger.className = 'mobile-burger'; // Style this in CSS
    
    // 2. Smooth Scrolling for Navigation Links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // 3. Dynamic Price Calculator
    // Automatically updates the total price based on selected room and nights
    const roomSelect = document.querySelector('#room-select'); // Add this ID to your HTML select
    const nightInput = document.querySelector('#nights');      // Add this ID to your HTML input
    const totalDisplay = document.querySelector('#total-price');

    const prices = {
        "King Studio": 36,
        "Executive 1-Bedroom": 55,
        "Luxury 2-Bedroom": 90
    };

    function calculateTotal() {
        const room = roomSelect.value;
        const nights = nightInput.value || 0;
        const total = prices[room] * nights;
        totalDisplay.innerText = `Total: $${total}`;
    }

    if(roomSelect && nightInput) {
        roomSelect.addEventListener('change', calculateTotal);
        nightInput.addEventListener('input', calculateTotal);
    }

    // 4. Scroll-to-Reveal Animation
    const observerOptions = { threshold: 0.1 };
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-visible');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.room-card, .amenity-box').forEach(el => {
        observer.observe(el);
    });
});