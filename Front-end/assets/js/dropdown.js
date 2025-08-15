/* Show Menu */
const showMenu = (toogleId,navId) => {
    const toogle = document.getElementById(toogleId),
          nav = document.getElementById(navId)
    toogle.addEventListener('click', () =>{
        nav.classList.toggle('show-menu')
        toogle.classList.toggle('show-icon')
    })
    
}
showMenu('nav_toogle','nav_menu')

const dropdownItem= document.querySelectorAll('.dropdown')
dropdownItem.forEach((item) => {
    const dropdownButton = item.querySelector('.dropdown-item')

    dropdownButton.addEventListener('click', () =>{
          toggleItem(item)
    })
})

const toggleItem = (item) => {
    const dropdownContainer = item.querySelector('.dropdown-container')

    if(item.classList.contains('show-dropdown')){
        dropdownContainer.removeAttribute('style')
        item.classList.remove('show-dropdown')
    } else{
        dropdownContainer.style.height = dropdownContainer.scrollHeight + 'px'
        item.classList.add('show-dropdown')
    }
}


document.addEventListener('DOMContentLoaded', function() {
    const dropdown = document.querySelector('.dropdown');
    const trigger = dropdown.querySelector('.dropdown-item');
    const menu = dropdown.querySelector('.dropdown-container');

    let overMenu = false;

    trigger.addEventListener('mouseenter', () => {
        dropdown.classList.add('show');
    });

    trigger.addEventListener('mouseleave', () => {
        setTimeout(() => {
            if (!overMenu) dropdown.classList.remove('show');
        }, 50);
    });

    menu.addEventListener('mouseenter', () => {
        overMenu = true;
    });

    menu.addEventListener('mouseleave', () => {
        overMenu = false;
        dropdown.classList.remove('show');
    });
});


