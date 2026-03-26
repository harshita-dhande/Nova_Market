document.addEventListener('DOMContentLoaded', () => {
    // Intersection Observer for staggered load
    const observerOptions = {
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // If it's a staggered-load container, trigger children
                if (entry.target.classList.contains('staggered-load')) {
                    const children = entry.target.children;
                    Array.from(children).forEach((child, index) => {
                        setTimeout(() => {
                            child.style.opacity = '1';
                            child.style.transform = 'translateY(0)';
                        }, index * 100);
                    });
                }
            }
        });
    }, observerOptions);

    // Initial state for staggered items
    document.querySelectorAll('.staggered-load > *').forEach(item => {
        item.style.opacity = '0';
        item.style.transform = 'translateY(40px)';
        item.style.transition = 'all 0.8s cubic-bezier(0.19, 1, 0.22, 1)';
    });

    document.querySelectorAll('.staggered-load, .card').forEach(el => {
        observer.observe(el);
    });

    // Custom Button Ripple Effect (Simplified)
    document.querySelectorAll('.btn').forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const rect = btn.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            btn.style.setProperty('--mouse-x', `${x}px`);
            btn.style.setProperty('--mouse-y', `${y}px`);
        });
    });

    // Sticky Nav Scroll Effect
    window.addEventListener('scroll', () => {
        const nav = document.querySelector('nav');
        if (window.scrollY > 50) {
            nav.style.transform = 'scale(0.95)';
            nav.style.background = 'rgba(10, 10, 10, 0.95)';
        } else {
            nav.style.transform = 'scale(1)';
            nav.style.background = 'rgba(20, 20, 20, 0.8)';
        }
    });
});
