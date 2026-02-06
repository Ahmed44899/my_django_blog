let stars = document.getElementById('stars');
let moon = document.getElementById('moon');
let boat = document.getElementById('boat');
let mountain3 = document.getElementById('mountain3');
let mountain4 = document.getElementById('mountain4');
let river = document.getElementById('river');
let centre_logo = document.getElementById('centre_logo');
let main = document.querySelector('.main');

onscroll = () => {
    let value = scrollY;
    stars.style.left = value + 'px';
    moon.style.top = value*4 + 'px';
    boat.style.left = value* 2.5 + 'px';
    river.style.top = value* 1.2 + 'px';
    mountain3.style.top = value* 1.2 + 'px';
    mountain4.style.top = value* 1.2 + 'px';
    centre_logo.style.top = value + 'px';
    centre_logo.style.fontSize = value + 'px';

    if (scrollY >= 69){
        centre_logo.style.fontSize = 69 + 'px';
        centre_logo.style.position = 'fixed';
    }
    if (scrollY >= 95){
        moon.style.display = 'none';
        main.style.background = 'linear-gradient(rgba(25, 2, 126, 1),rgba(49, 2, 124, 1))';
    } else {
        moon.style.display = 'block';
        main.style.background = 'linear-gradient(rgb(77, 1, 87),rgb(24, 0, 37))'
    }
    if (scrollY >= 190){
        centre_logo.style.display = 'none';

    } else {
        centre_logo.style.display = 'block';
    }
}