/* ============================
   ANIMACIONES SCROLL
============================ */
const elementos = document.querySelectorAll('.fade-scroll');

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("show");
        }
    });
}, { threshold: 0.2 });

elementos.forEach(el => observer.observe(el));


/* ============================
   MAPA LEAFLET CON CORAZONES
============================ */
var map = L.map('map').setView([-36.605, -72.095], 14);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 18,
}).addTo(map);

/* ICONO DE CORAZÓN */
var heartIcon = L.icon({
    iconUrl: "data:image/svg+xml;base64,PHN2ZyBmaWxsPSIjZDYzMTU1IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0MCIgaGVpZ2h0PSI0MCIgdmlld0JveD0iMCAwIDI0IDI0Ij48cGF0aCBkPSJNMTIgMjEuMzVsLTEuNDUtMS4zQzYuMjIgMTUuNTggNCAxMy4yMyA0IDEwLjUgNCA3Ljc2IDYuMjYgNSA5IDUgMTAuNDMgNSA0LjUgNy43NiA0LjUgMTAuNSAzIDEzLjI0IDUuNzYgMTUgOC41IDE1YzIuNzQgMCA1LTIuMjYgNS01czItNSA1LTVzNSA0LjI2IDUgNXMtMi4yNiA0LjUtNSA0LjVjLTEuNzQgMC0zLjI0LTEuMDItNC41LTEuOTVsLTEuNDUgMS4zWiIvPjwvc3ZnPg==",
    iconSize: [45, 45],
    iconAnchor: [22, 42],
    popupAnchor: [0, -40]
});

/* Puntos personalizados */
var puntos = [
    { coords: [-36.602269, -72.106104], titulo: "❤️ Nuestro primer beso" },
    { coords: [-36.610197, -72.093849], titulo: "🌭 Nuestro primer completo" },
    { coords: [-36.607064, -72.085816], titulo: "🏡 Casa Tere" },
    { coords: [-36.608042, -72.078834], titulo: "🏠 Casa Diego" },
    { coords: [-36.608168, -72.109500], titulo: "📚 Aula" },
    { coords: [-36.609489, -72.094346], titulo: "💪 El Gym" }
];

puntos.forEach(p => {
    L.marker(p.coords, { icon: heartIcon })
        .addTo(map)
        .bindPopup(`<b>${p.titulo}</b>`);
});


/* ============================
   CORAZONES FLOTANDO
============================ */
function crearCorazon() {
    const heart = document.createElement("div");
    heart.classList.add("heart");
    heart.innerHTML = "❤️";

    heart.style.left = Math.random() * 100 + "vw";
    heart.style.animationDuration = (4 + Math.random() * 4) + "s";

    document.getElementById("floating-hearts").appendChild(heart);

    setTimeout(() => heart.remove(), 7000);
}

setInterval(crearCorazon, 800);
