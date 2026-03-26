const cities = [
    { id: 'meerut', name: 'Meerut', image: 'assets/meerut.png', intro_text: 'Discover the historic Kali Paltan Temple and the vibrant spirit of this revolutionary city near Delhi.' },
    { id: 'mumbai', name: 'Mumbai', image: 'assets/mumbai.jpg', intro_text: 'From colonial heritage to the high-speed pulse of the future.' },
    { id: 'goa', name: 'Goa', image: 'assets/goa.jpg', intro_text: 'Find the party and the introspective silence of hidden coves.' },
    { id: 'surat', name: 'Surat', image: 'assets/surat.jpg', intro_text: 'Where the diamond capital meets ancient silk weaving traditions.' },
    { id: 'udaipur', name: 'Udaipur', image: 'assets/udaipur.png', intro_text: 'Royal grandeur reflected in the serene waters of Pichola.' },
    { id: 'lucknow', name: 'Lucknow', image: 'assets/lucknow.png', intro_text: 'A tapestry of delicate embroidery and majestic monuments.' },
    { id: 'hyderabad', name: 'Hyderabad', image: 'assets/hyderabad.png', intro_text: 'The historic Charminar stands alongside the digital heart of India.' },
    { id: 'kashmir', name: 'Kashmir', image: 'assets/kashmir.png', intro_text: 'The serene Dal Lake and the rugged beauty of the snow-clad peaks.' },
    { id: 'ahmedabad', name: 'Ahmedabad', image: 'assets/ahmedabad.png', intro_text: 'Where ancient pols meet the modern spirit of enterprise.' }
];

// --- BACKEND INTEGRATION ---
const API_BASE = 'http://localhost:3000/api';

async function fetchBlogs() {
    try {
        const res = await fetch(`${API_BASE}/blogs`);
        return await res.json();
    } catch (err) {
        console.error('Error fetching blogs:', err);
        return [];
    }
}

async function trackView(blogId) {
    fetch(`${API_BASE}/blogs/${blogId}/view`, { method: 'POST' });
}

async function fetchComments(blogId) {
    try {
        const res = await fetch(`${API_BASE}/blogs/${blogId}/comments`);
        return await res.json();
    } catch (err) {
        return [];
    }
}

async function postComment(blogId, author, text) {
    const res = await fetch(`${API_BASE}/blogs/${blogId}/comments`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ author, text })
    });
    return await res.json();
}

document.addEventListener('DOMContentLoaded', () => {
    // Splash screen fade out
    const splash = document.getElementById('splash-screen');
    window.addEventListener('load', () => {
        setTimeout(() => {
            splash.classList.add('fade-out');
            setTimeout(() => splash.remove(), 800);
        }, 1500); // Give users time to admire the logo
    });

    // Navigation & Views
    const navLinks = document.querySelectorAll('.nav-item');
    const views = document.querySelectorAll('.view');
    const cityMount = document.getElementById('city-mount');
    const modal = document.getElementById('city-modal');
    const modalBody = document.getElementById('modal-body');
    const closeModal = document.querySelector('.close-modal');

    // Theme logic
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) body.className = savedTheme;

    themeToggle.addEventListener('click', () => {
        const currentMode = body.classList.contains('light-mode') ? 'light-mode' : 'dark-mode';
        const newMode = currentMode === 'light-mode' ? 'dark-mode' : 'light-mode';
        body.classList.replace(currentMode, newMode);
        localStorage.setItem('theme', newMode);
    });

    // Mobile Menu Toggle
    const menuToggle = document.getElementById('mobile-menu-toggle');
    const navLinksList = document.querySelector('.nav-links');

    if (menuToggle) {
        menuToggle.addEventListener('click', () => {
            menuToggle.classList.toggle('active');
            navLinksList.classList.toggle('active');
            document.body.style.overflow = navLinksList.classList.contains('active') ? 'hidden' : 'auto';
        });
    }

    // View Switching Logic
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href').substring(1) + '-view';

            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');

            views.forEach(view => {
                view.classList.remove('active');
                if (view.id === targetId) view.classList.add('active');
            });

            // Close mobile menu if open
            if (navLinksList.classList.contains('active')) {
                menuToggle.classList.remove('active');
                navLinksList.classList.remove('active');
                document.body.style.overflow = 'auto';
            }

            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    });

    // Populate City Grid
    async function renderDestinations() {
        const blogs = await fetchBlogs();
        cityMount.innerHTML = blogs.map(city => `
            <div class="city-card" data-id="${city.id}">
                <div class="city-image-container">
                    <img src="${city.image}" alt="${city.name}">
                </div>
                <h3 class="city-name">${city.name}</h3>
            </div>
        `).join('');

        // Add event listeners to cards
        document.querySelectorAll('.city-card').forEach(card => {
            card.addEventListener('click', () => {
                const cityId = card.getAttribute('data-id');
                const city = blogs.find(c => c.id == cityId);
                openCityModal(city);
            });
        });
    }

    renderDestinations();

    async function openCityModal(city) {
        trackView(city.id);
        const comments = await fetchComments(city.id);
        
        modalBody.innerHTML = `
            <div class="modal-brand-header">
                <img src="assets/logo.png" alt="2 WAYS AROUND Logo" class="modal-logo">
            </div>
            <img src="${city.image}" alt="${city.name}" class="modal-city-image">
            <h2 class="modal-city-name">${city.name}</h2>
            <div class="modal-city-text">
                <div class="city-full-text">${city.intro_text}</div>
                <div class="modal-views">
                    <span>${city.views + 1} Views</span>
                </div>
                <div class="modal-comments-section">
                    <h3>Comments</h3>
                    <div id="comments-list">
                        ${comments.length > 0 ? comments.map(c => `
                            <div class="comment">
                                <strong>${c.author}</strong>
                                <p>${c.text}</p>
                            </div>
                        `).join('') : '<p style="opacity:0.5">No comments yet. Be the first!</p>'}
                    </div>
                    <form id="modal-comment-form">
                        <input type="text" id="comment-author" placeholder="Your Name" required>
                        <textarea id="comment-text" placeholder="Add a comment..." required></textarea>
                        <button type="submit">Post Comment</button>
                    </form>
                </div>
            </div>
        `;
        modal.style.display = 'block';
        document.body.style.overflow = 'hidden';

        // Add comment listener
        const commentForm = document.getElementById('modal-comment-form');
        commentForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const author = document.getElementById('comment-author').value;
            const text = document.getElementById('comment-text').value;
            await postComment(city.id, author, text);
            // Re-fetch and update modal partially to keep scroll position if possible, 
            // but for simplicity we re-render
            const updatedBlogDataResponse = await fetch(`${API_BASE}/blogs/${city.id}`);
            const updatedBlogData = await updatedBlogDataResponse.json();
            openCityModal(updatedBlogData); 
        });
    }

    closeModal.addEventListener('click', () => {
        modal.style.display = 'none';
        document.body.style.overflow = 'auto';
    });

    window.onclick = (event) => {
        if (event.target == modal) {
            modal.style.display = 'none';
            document.body.style.overflow = 'auto';
        }
    };

    // Review Form
    const reviewForm = document.getElementById('review-form');
    const reviewsList = document.getElementById('reviews-list');

    if (reviewForm) {
        reviewForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const text = document.getElementById('review-input').value;
            const name = document.getElementById('name-input').value;

            if (text && name) {
                const newReview = document.createElement('div');
                newReview.className = 'review-card';
                newReview.innerHTML = `
                    <p class="review-text">"${text}"</p>
                    <p class="review-author">- ${name}</p>
                `;
                reviewsList.prepend(newReview);
                reviewForm.reset();
            }
        });
    }

    // Scroll to Top logic
    const scrollTopBtn = document.getElementById('scroll-top');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 500) {
            scrollTopBtn.classList.add('visible');
        } else {
            scrollTopBtn.classList.remove('visible');
        }
    });

    scrollTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // Parallax for hero
    window.addEventListener('scroll', () => {
        const scrolled = window.scrollY;
        const heroImage = document.querySelector('.hero-image');
        if (heroImage && document.getElementById('home-view').classList.contains('active')) {
            heroImage.style.transform = `scale(1.1) translateY(${scrolled * 0.1}px)`;
        }
    });

    // --- NEW: Blog Publishing & Auth Logic ---
    const authSection = document.getElementById('auth-section');
    const publisherSection = document.getElementById('publisher-section');
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    const showLoginBtn = document.getElementById('show-login');
    const showRegisterBtn = document.getElementById('show-register');
    const logoutBtn = document.getElementById('logout-btn');
    const exploreBtn = document.getElementById('explore-btn');

    // Explore Destinations scroll
    if (exploreBtn) {
        exploreBtn.addEventListener('click', () => {
            const destView = document.getElementById('destinations-view');
            // Switch view if not already active
            navLinks.forEach(l => l.classList.remove('active'));
            const destLink = document.querySelector('a[href="#destinations"]');
            if (destLink) destLink.classList.add('active');
            
            views.forEach(v => v.classList.remove('active'));
            destView.classList.add('active');
            
            destView.scrollIntoView({ behavior: 'smooth' });
        });
    }

    // Toggle between Login and Register
    if (showLoginBtn) {
        showLoginBtn.addEventListener('click', () => {
            loginForm.classList.remove('hidden');
            registerForm.classList.add('hidden');
            showLoginBtn.classList.add('active');
            showRegisterBtn.classList.remove('active');
        });

        showRegisterBtn.addEventListener('click', () => {
            loginForm.classList.add('hidden');
            registerForm.classList.remove('hidden');
            showLoginBtn.classList.remove('active');
            showRegisterBtn.classList.add('active');
        });

        // Simulated Authentication
        const handleAuth = (e) => {
            e.preventDefault();
            // Simulate success
            authSection.classList.add('hidden');
            publisherSection.classList.remove('hidden');
            const email = e.target.querySelector('input[type="email"]').value;
            document.getElementById('user-display-name').textContent = email.split('@')[0];
        };

        loginForm.addEventListener('submit', handleAuth);
        registerForm.addEventListener('submit', handleAuth);

        logoutBtn.addEventListener('click', () => {
            authSection.classList.remove('hidden');
            publisherSection.classList.add('hidden');
        });

        // Blog Submission
        const blogForm = document.getElementById('blog-form');
        if (blogForm) {
            blogForm.addEventListener('submit', (e) => {
                e.preventDefault();
                alert('Your perspective has been submitted for review! 🌍');
                blogForm.reset();
            });
        }
    }
});
