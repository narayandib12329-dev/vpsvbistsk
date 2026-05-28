/* Custom JavaScript for VBIS Tinsukia Website */

document.addEventListener("DOMContentLoaded", function() {
    const currentLocation = location.href;
    const menuItems = document.querySelectorAll('.navbar-nav .nav-link');
    
    // 1. Highlight active navigation link
    let matched = false;
    for (let i = 0; i < menuItems.length; i++) {
        if (menuItems[i].href === currentLocation) {
            menuItems[i].classList.add("text-warning");
            const parentLi = menuItems[i].closest('.nav-item');
            if(parentLi) parentLi.classList.add("active");
            matched = true;
        }
    }
    
    if(!matched) {
        for (let i = 0; i < menuItems.length; i++) {
            if (menuItems[i].href !== window.location.origin + '/' && currentLocation.includes(menuItems[i].href)) {
                menuItems[i].classList.add("text-warning");
                const parentLi = menuItems[i].closest('.nav-item');
                if(parentLi) parentLi.classList.add("active");
            }
        }
    }

    // 2. Navbar shrink effect on scroll
    const navbar = document.querySelector('.main-nav');
    if (navbar) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 50) {
                navbar.classList.add('shadow');
                navbar.style.paddingTop = '5px';
                navbar.style.paddingBottom = '5px';
            } else {
                navbar.classList.remove('shadow');
                navbar.style.paddingTop = '10px';
                navbar.style.paddingBottom = '10px';
            }
        });
    }
});