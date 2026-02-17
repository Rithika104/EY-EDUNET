// Basic GSAP animations
document.addEventListener('DOMContentLoaded', () => {
    gsap.from('.navbar', {
        y: -100,
        opacity: 0,
        duration: 1,
        ease: 'power4.out'
    });

    gsap.from('.glass-card', {
        scale: 0.9,
        opacity: 0,
        duration: 1,
        delay: 0.3,
        ease: 'back.out(1.7)'
    });

    gsap.from('.upload-section', {
        x: -50,
        opacity: 0,
        duration: 0.8,
        delay: 0.5,
        ease: 'power2.out'
    });

    gsap.from('.result-section', {
        x: 50,
        opacity: 0,
        duration: 0.8,
        delay: 0.7,
        ease: 'power2.out'
    });
});
